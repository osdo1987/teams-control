import os
import uuid
import base64
from flask import Blueprint, jsonify, request, current_app
from app.extensions import db
from app.models.club import Club
from app.models.user import User
from app.models.athlete import Athlete, Guardian, MedicalInfo, AcademicInfo
from app.models.trainer import TrainerProfile
from app.models.group import Group, GroupHistory
from app.utils.standardize import standardize_data, standardize_name, standardize_upper
from flask_bcrypt import Bcrypt
from flask_jwt_extended import jwt_required, get_jwt_identity
from itsdangerous import URLSafeSerializer, BadSignature
from datetime import date, datetime, timedelta
import re
from werkzeug.utils import secure_filename

# Allowed extensions for image uploads
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

bcrypt = Bcrypt()
registration_bp = Blueprint('registration', __name__, url_prefix='/api/registration')


def _invite_serializer():
    secret = current_app.config.get('JWT_SECRET_KEY') or current_app.config.get('SECRET_KEY') or 'dev-invite-secret'
    return URLSafeSerializer(secret, salt='club-registration-invite')


def _create_invite_token(club_id, role, created_by=None, group_id=None, expires_in_days=15):
    payload = {
        'club_id': int(club_id),
        'role': role,
        'created_by': int(created_by) if created_by else None,
        'group_id': int(group_id) if group_id else None,
        'exp': (datetime.utcnow() + timedelta(days=expires_in_days)).timestamp(),
    }
    return _invite_serializer().dumps(payload)


def _read_invite_token(token):
    try:
        data = _invite_serializer().loads(token)
    except BadSignature:
        return None, 'El enlace de registro no es válido'
    exp = data.get('exp')
    if exp and datetime.utcnow().timestamp() > float(exp):
        return None, 'El enlace de registro expiró'
    role = (data.get('role') or '').upper()
    if role not in ('ATHLETE', 'TRAINER'):
        return None, 'El enlace de registro no es válido'
    club = Club.query.get(data.get('club_id'))
    if not club or not club.is_active:
        return None, 'Club no encontrado'
    return {**data, 'role': role, 'club': club}, None

@registration_bp.route('/clubs', methods=['GET'])
def get_available_clubs():
    """Get clubs that accept athlete registrations"""
    clubs = Club.query.filter_by(subscription_status='ACTIVE').all()
    result = []
    for club in clubs:
        result.append({
            'id': club.id,
            'name': club.name,
            'slug': club.slug,
            'logo_url': club.logo_url,
            'primary_color': club.primary_color,
            'sport': club.sport,
        })
    return jsonify(result), 200

@registration_bp.route('/invite', methods=['POST'])
@jwt_required()
def create_registration_invite():
    """Create a public registration link for athletes or trainers of a club."""
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    if not current_user or current_user.role not in ('SUPER_ADMIN', 'ADMIN'):
        return jsonify({"error": "No autorizado"}), 403

    data = request.get_json() or {}
    role = (data.get('role') or 'ATHLETE').upper()
    if role not in ('ATHLETE', 'TRAINER'):
        return jsonify({"error": "Rol inválido"}), 400

    club_id = data.get('club_id') or current_user.club_id
    if current_user.role == 'ADMIN':
        club_id = current_user.club_id
    if not club_id:
        return jsonify({"error": "club_id es requerido"}), 400

    club = Club.query.get(club_id)
    if not club or not club.is_active:
        return jsonify({"error": "Club no encontrado"}), 404

    group_id = data.get('group_id')
    if group_id:
        group = Group.query.get(group_id)
        if not group or group.club_id != club.id:
            return jsonify({"error": "Grupo no válido para este club"}), 400

    token = _create_invite_token(club.id, role, created_by=current_user.id, group_id=group_id)
    return jsonify({
        "token": token,
        "role": role,
        "club_id": club.id,
        "club_name": club.name,
        "club_slug": club.slug,
        "group_id": group_id,
    }), 201


@registration_bp.route('/invite/<token>', methods=['GET'])
def get_registration_invite(token):
    """Public info for a registration invite link."""
    invite, error = _read_invite_token(token)
    if error:
        return jsonify({"error": error}), 404
    club = invite['club']
    group = None
    if invite.get('group_id'):
        group = Group.query.get(invite['group_id'])
        if not group or group.club_id != club.id:
            group = None
    return jsonify({
        "valid": True,
        "role": invite['role'],
        "club": {
            "id": club.id,
            "name": club.name,
            "slug": club.slug,
            "logo_url": club.logo_url,
            "primary_color": club.primary_color,
            "sport": club.sport,
        },
        "group": {"id": group.id, "name": group.name} if group else None,
    }), 200


@registration_bp.route('/upload-photo', methods=['POST'])
def upload_athlete_photo():
    """
    Upload an athlete profile photo as Base64 (used during registration)
    Converts the image to base64 and returns a data URI.
    No files are saved to disk.
    """
    if 'file' not in request.files:
        return jsonify({"error": "No se proporcionó archivo"}), 400

    file = request.files['file']
    if file.filename == '' or not allowed_file(file.filename):
        return jsonify({"error": "Tipo de archivo no válido. Permitidos: png, jpg, jpeg, gif, webp"}), 400

    # Check file size (5MB max)
    file.seek(0, os.SEEK_END)
    file_size = file.tell()
    file.seek(0)
    if file_size > 5 * 1024 * 1024:
        return jsonify({"error": "Archivo demasiado máximo. Máximo 5MB"}), 400

    # Read file and convert to base64
    file_data = file.read()
    ext = file.filename.rsplit('.', 1)[1].lower()

    mime_map = {
        'png': 'image/png',
        'jpg': 'image/jpeg',
        'jpeg': 'image/jpeg',
        'gif': 'image/gif',
        'webp': 'image/webp',
    }
    mime_type = mime_map.get(ext, 'image/png')

    b64_string = base64.b64encode(file_data).decode('utf-8')
    data_uri = f"data:{mime_type};base64,{b64_string}"

    return jsonify({"url": data_uri, "filename": file.filename}), 200


@registration_bp.route('/register', methods=['POST'])
def register_athlete():
    """Register a new athlete or trainer (self-registration). Supports invite token."""
    data = request.get_json() or {}
    if not data:
        return jsonify({"error": "Datos requeridos"}), 400

    invite = None
    token = data.get('token')
    if token:
        invite, invite_error = _read_invite_token(token)
        if invite_error:
            return jsonify({"error": invite_error}), 400

    role = (invite['role'] if invite else (data.get('role') or 'ATHLETE')).upper()
    if role not in ('ATHLETE', 'TRAINER'):
        return jsonify({"error": "Rol inválido"}), 400

    data = standardize_data(data, {
        'first_name': 'standardize_name',
        'last_name': 'standardize_name',
        'email': 'lower',
        'phone': 'phone',
        'identification_number': 'upper',
        'address': 'standardize_text',
    })

    required = ['first_name', 'last_name', 'identification_number', 'password']
    for field in required:
        if not data.get(field):
            return jsonify({"error": f"El campo {field} es requerido"}), 400
    if not invite and not data.get('club_id'):
        return jsonify({"error": "El campo club_id es requerido"}), 400

    club_id = invite['club'].id if invite else data['club_id']
    club = Club.query.get(club_id)
    if not club:
        return jsonify({"error": "Club no encontrado"}), 404

    existing = User.query.filter_by(identification_number=data['identification_number'], club_id=club.id).first()
    if existing:
        return jsonify({"error": "Ya existe un usuario con este número de identificación en este club"}), 400

    if data.get('email'):
        existing_email = User.query.filter_by(email=data['email']).first()
        if existing_email:
            return jsonify({"error": "Este email ya está registrado"}), 400

    if len(data['password']) < 6:
        return jsonify({"error": "La contraseña debe tener al menos 6 caracteres"}), 400

    hashed_password = bcrypt.generate_password_hash(data['password']).decode('utf-8')
    user = User(
        club_id=club.id,
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data.get('email', ''),
        phone=data.get('phone', ''),
        identification_number=data['identification_number'],
        password_hash=hashed_password,
        role=role,
        is_active=True,
    )
    db.session.add(user)
    db.session.flush()

    if role == 'ATHLETE':
        athlete = Athlete(
            user_id=user.id,
            birth_date=None,
            phone=data.get('phone', ''),
            address=data.get('address', ''),
            photo_url=data.get('photo_url', None),
        )
        if data.get('birth_date'):
            try:
                athlete.birth_date = date.fromisoformat(data['birth_date'])
            except Exception:
                pass
        db.session.add(athlete)
        db.session.flush()

        if data.get('guardian_name'):
            guardian = Guardian(
                athlete_id=athlete.id,
                name=standardize_name(data['guardian_name']),
                relationship=data.get('guardian_relationship', ''),
                phone=phone_clean(data.get('guardian_phone', '')),
                email=standardize_lower(data.get('guardian_email', '')),
            )
            db.session.add(guardian)

        if data.get('blood_type') or data.get('allergies') or data.get('medical_conditions') or data.get('emergency_contact'):
            medical = MedicalInfo(
                athlete_id=athlete.id,
                blood_type=standardize_upper(data.get('blood_type', '')),
                allergies=data.get('allergies', ''),
                conditions=data.get('medical_conditions', ''),
                emergency_contact=data.get('emergency_contact', ''),
            )
            db.session.add(medical)

        if data.get('school_name') or data.get('grade'):
            academic = AcademicInfo(
                athlete_id=athlete.id,
                school_name=standardize_name(data.get('school_name', '')),
                grade=data.get('grade', ''),
            )
            db.session.add(academic)

        group_id = invite.get('group_id') if invite else data.get('group_id')
        if group_id:
            group = Group.query.get(group_id)
            if group and group.club_id == club.id:
                group.athletes.append(athlete)
                db.session.add(GroupHistory(athlete_id=athlete.id, group_id=group.id, action='JOINED'))
    else:
        profile = TrainerProfile(
            user_id=user.id,
            specialization=data.get('specialization') or '',
            bio=data.get('bio') or '',
        )
        db.session.add(profile)

    db.session.commit()
    return jsonify({
        "message": "Registro exitoso. Ahora puedes iniciar sesión.",
        "user_id": user.id,
        "club_slug": club.slug,
        "role": role,
    }), 201

def phone_clean(value):
    """Clean phone number helper"""
    if not value or not isinstance(value, str):
        return value
    import re
    return re.sub(r'[^\d+]', '', value.strip())


def standardize_lower(value):
    """Lowercase helper"""
    if not value or not isinstance(value, str):
        return value
    return value.strip().lower()


def standardize_upper(value):
    """Uppercase helper"""
    if not value or not isinstance(value, str):
        return value
    return value.strip().upper()


def standardize_name(value):
    """Name standardization helper"""
    if not value or not isinstance(value, str):
        return value
    value = value.strip()
    if not value:
        return value
    words = value.split()
    result = []
    for word in words:
        lower_word = word.lower()
        if lower_word in ('de', 'del', 'la', 'los', 'las', 'y', 'e', 'el'):
            result.append(lower_word)
        else:
            result.append(word.capitalize())
    if result:
        result[0] = result[0].capitalize()
    return ' '.join(result)