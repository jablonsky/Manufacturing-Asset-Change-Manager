from datetime import datetime, timezone
from token import OP
from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from sqlalchemy.orm import Mapped
from app import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import login


# user login session
@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))

''' define initial database structure '''

class User(UserMixin, db.Model):
    ''' Added UserMixin as Flask-Login Module  '''

    # __tablename__ = 'user' if name not defined different that class , the class name will taken for table name 

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(64), index=True)
    surname: so.Mapped[str] = so.mapped_column(sa.String(64), index=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), index=True, unique=True)
    password_hash: so.Mapped[str] = so.mapped_column(sa.String(256), nullable=False)

    role: so.Mapped[str] = so.mapped_column(sa.String(30))
    can_add_assets: so.Mapped[bool] = so.mapped_column(sa.Boolean(), server_default=sa.false())
    active: so.Mapped[bool] = so.mapped_column(sa.Boolean(), default=True)
    created_at: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    @property
    def is_active(self):
        return self.active

    @property
    def may_add_assets(self):
        if not self.active:
            return False

        if self.role in ('admin', 'super_user', 'engineering_manager'):
            return True

        return self.role == 'user' and bool(self.can_add_assets)



    def __repr__(self):
        return '<User {} >'.format(self.name, self.email)
    

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)



class ContactMessage(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(80))
    email: so.Mapped[str] = so.mapped_column(sa.String(120))
    subject: so.Mapped[str] = so.mapped_column(sa.String(140))
    message: so.Mapped[str] = so.mapped_column(sa.Text())
    created_at: so.Mapped[datetime] = so.mapped_column(index=True, default=lambda:datetime.now(timezone.utc))
    email_sent: so.Mapped[bool] = so.mapped_column(sa.Boolean(), default=False)
    email_error: so.Mapped[Optional[str]] = so.mapped_column(sa.Text())


    def __repr__(self):
        return f'<ContactMessage {self.subject}>'


class EngineeringChangeRequest(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)

    title: so.Mapped[str] = so.mapped_column(sa.String(140))
    reason: so.Mapped[str] = so.mapped_column(sa.Text())
    status: so.Mapped[str] = so.mapped_column(sa.String(30), default='draft')
    priority: so.Mapped[str] = so.mapped_column(sa.String(20), default='medium')

    created_by_user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey('user.id'))
    created_by: so.Mapped[User] = so.relationship('User', foreign_keys=[created_by_user_id])

    created_at: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id))
    owner: so.Mapped[User] = so.relationship('User', foreign_keys=[user_id])

    def __repr__(self):
        return f'<ECR {self.title}>'
    

class ECRAttachment(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)

    original_filename: so.Mapped[str] = so.mapped_column(sa.String(255))
    stored_filename: so.Mapped[str] = so.mapped_column(sa.String(255))
    file_type: so.Mapped[str] = so.mapped_column(sa.String(80))
    stage_at_upload: so.Mapped[str] = so.mapped_column(sa.String(80), default='unknown')
    

    upload_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    ecr_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(EngineeringChangeRequest.id))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id))


    def __repr__(self):
        return f'<ECRAttachment {self.original_filename}'

    

class ECRComment(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)

    body: so.Mapped[str] = so.mapped_column(sa.Text())
    created_at: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True),
                                                       default=lambda: datetime.now(timezone.utc))

    ecr_id: so.Mapped[int] = so.mapped_column(
        sa.ForeignKey(EngineeringChangeRequest.id))

    user_id: so.Mapped[int] = so.mapped_column(
        sa.ForeignKey(User.id)
    )

    author: so.Mapped[User] = so.relationship('User', foreign_keys=[user_id])

    def __repr__(self) -> str:
        return f'<ECRComment {self.id} for ECR {self.ecr_id}>'

class ManufacturingCell(db.Model):
    __tablename__ = 'manufacturing_cell'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    code: so.Mapped[str] = so.mapped_column(sa.String(100), unique=True)
    active: so.Mapped[bool] = so.mapped_column(sa.Boolean(), server_default=sa.true())


class ECRAuditLog(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)

    action: so.Mapped[str] = so.mapped_column(sa.String(80))
    detail: so.Mapped[str] = so.mapped_column(sa.Text())

    old_status: so.Mapped[Optional[str]] = so.mapped_column(sa.String(30))  
    new_status: so.Mapped[Optional[str]] = so.mapped_column(sa.String(30))  

    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    ecr_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(EngineeringChangeRequest.id))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id))
    actor: so.Mapped[User] = so.relationship('User', foreign_keys=[user_id])

    def __repr__(self) -> str:
        return f'<ECRAuditLog {self.action} for ECR {self.ecr_id}>'


    
class Asset(db.Model):
    __tablename__ = 'asset'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    asset_tag: so.Mapped[str] = so.mapped_column(sa.String(30), unique=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(100))
    location: so.Mapped[str] = so.mapped_column(sa.String(100))
    cell_id: so.Mapped[Optional[int]] = so.mapped_column(sa.ForeignKey('manufacturing_cell.id', name='fk_asset_cell_id_manufacturing_cell'))
    status: so.Mapped[str] = so.mapped_column(sa.String(30), default='planned')

class AssetNetwork(db.Model):
    __tablename__ = 'asset_network'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    asset_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey('asset.id'), unique=True)
    hostname: so.Mapped[str] = so.mapped_column(sa.String(100))
    ip_address: so.Mapped[str] = so.mapped_column(sa.String(45), unique=True)
    prefix_length: so.Mapped[int] = so.mapped_column()
    vlan: so.Mapped[Optional[str]] = so.mapped_column(sa.String(100))
    purdue_level: so.Mapped[str] = so.mapped_column(sa.String(10))
    zone: so.Mapped[str] = so.mapped_column(sa.String(100))
    purpose: so.Mapped[str] = so.mapped_column(sa.String(250))

class ECRAsset(db.Model):
    __tablename__ = 'ecr_asset'

    ecr_id: so.Mapped[int] = so.mapped_column(
        sa.ForeignKey('engineering_change_request.id'), primary_key=True
    )
    asset_id: so.Mapped[int] = so.mapped_column(
        sa.ForeignKey('asset.id'), primary_key=True
    )

    