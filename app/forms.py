from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField, FileRequired
from werkzeug.exceptions import LengthRequired
from wtforms import BooleanField, PasswordField, StringField, SelectField, SubmitField, TextAreaField, IntegerField, SelectMultipleField
from wtforms.validators import DataRequired, Email, Optional, ValidationError, EqualTo, Length, URL, IPAddress, InputRequired, NumberRange
import sqlalchemy as sa
from app import db
from app.models import User


class LoginForm(FlaskForm):
	email = StringField('Email', validators=[DataRequired(), Email()])
	password = PasswordField('Password', validators=[DataRequired()])
	remember_me = BooleanField('Remember me')
	submit = SubmitField('Sign in')


class RegistrationForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(max=80)], render_kw={'maxlength': 80}) 
    surname = StringField('Surname', validators=[DataRequired(),Length(max=80)], render_kw={'maxlength': 80}) 
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)], render_kw={'maxlength': 120}) # validate that the email is a correct structure
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField(
        'Repeat Password', validators=[DataRequired(), EqualTo('password')]) # check that both passwords matches
    submit = SubmitField('Register')

    '''  validate email address that does not exist in the database '''
        
    def validate_email(self, email):
        user_email = db.session.scalar(sa.select(User).where(User.email == email.data))
        if user_email is not None:
            raise ValidationError('This email address is registered. Please login using your email to engineering platform.')


class ContactForm(FlaskForm):
    name = StringField('Your name ',validators=[DataRequired(), Length(max=80)],render_kw={'maxlength': 80})
    email = StringField('Email address',validators=[DataRequired(), Email(), Length(max=120)],render_kw={'maxlength': 120})
    subject = StringField('Subject',validators=[DataRequired(), Length(max=140)],render_kw={'maxlength': 140})
    message = TextAreaField('Message',validators=[DataRequired(), Length(max=2000)],render_kw={'maxlength': 2000})
    submit = SubmitField('Send message')


class AvatarForm(FlaskForm):
    profile_image = FileField('Profile picture',validators=[FileAllowed(['jpg', 'jpeg', 'png', 'webp'], 'Only PNG, JPG or WEB images are allowed.')])
    submit = SubmitField('Upload profile picture')


class EngineerProfileForm(FlaskForm):
    job_title = StringField('Job title', validators=[Optional(), Length(max=120)])
    department = StringField('Job title', validators=[Optional(), Length(max=120)])
    company = StringField('Company / Organisation', validators=[Optional(), Length(max=120)])
    location = StringField('Location', validators=[Optional(), Length(max=120)])
    
    engineering_focus = StringField('Engineering focus', validators=[Optional(), Length(max=255)])
    bio = TextAreaField('Professional bio', validators=[Optional(), Length(max=1000)])

    current_project = StringField('Current project', validators=[Optional(), Length(max=160)])
    project_goal = StringField('Project goal', validators=[Optional(), Length(max=255)])
    analysis_tools = StringField('Analyses tools', validators=[Optional(), Length(max=255)])
    report_signature = TextAreaField('Report signature', validators=[Optional(), Length(max=500)])
    
    website = StringField('Website / blog', validators=[Optional(),URL(), Length(max=255)])
    github = StringField('Github profile', validators=[Optional(),URL(), Length(max=255)])

    show_profile_publicly = BooleanField('Allow this profile to be visible in shared cases.')
    submit = SubmitField('Save profile')


class ECRForm(FlaskForm):
     title = StringField('Change title', validators=[DataRequired(), Length(max=140)])
     reason = TextAreaField('Reason for change', validators=[DataRequired(), Length(max=2000)])
     affected_assets = SelectMultipleField('Affected assets', choices=[], coerce=int)

     priority = SelectField(
          'Priority',
          choices = [
               ('low', 'Low'),
               ('medium', 'Medium'),
               ('high', 'High'),
               ('critical', 'Critical')
          ],
          default='medium',
          validators=[DataRequired()]
     )


     attachment = FileField(
          'Attachment', 
          validators=[FileAllowed(['jpg','jpeg','png','webp','pdf','doc', 'docx', 'xls', 'xlsx', 'csv', 'txt'],
                      'Only images, PDF, Word, Excel, CSV, or text files are allowd.'
     )])

     submit = SubmitField('Create ECR')

class ECRCommentForm(FlaskForm):
     body = TextAreaField('Add comment', validators=[DataRequired(),Length(max=1200)])
     submit = SubmitField('Add comment')

class AssetForm(FlaskForm):
    asset_tag = StringField('Asset tag', validators=[DataRequired(), Length(max=30)])
    name = StringField('Name', validators=[DataRequired(), Length(max=100)])
    location = SelectField('Location', choices=[], coerce=int, validators=[DataRequired()])

    status = SelectField(
        'Status',
        choices=[
            ('planned', 'Planned'),
            ('active', 'In service'),
            ('inactive', 'Inactive'),
            ('maintenance', 'Maintenance'),
            ('decommissioned', 'Decommissioned'),
        ],
        default='planned',
        validators=[DataRequired()],
    )

    submit = SubmitField('Save asset')


class AssetPermissionForm(FlaskForm):
    can_add_assets = BooleanField('Allow this user to add assets')
    submit = SubmitField('Save permission')

class AssetEditForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(max=100)])
    location = SelectField('Location', choices=[], coerce=int, validators=[DataRequired()])
    submit = SubmitField('Save changes')


class AssetNetworkForm(FlaskForm):
    hostname = StringField('Hostname', validators=[DataRequired(), Length(max=100)])
    ip_address = StringField(
        'IPv4 address', validators=[DataRequired(), IPAddress(ipv4=True, ipv6=False)]
    )
    prefix_length = IntegerField(
        'Subnet prefix length', validators=[InputRequired(), NumberRange(min=0, max=32)]
    )
    vlan = StringField('VLAN', validators=[Optional(), Length(max=100)])

    purdue_level = SelectField('Purdue level', choices=[
        ('', 'Select a Purdue level'),
        ('0', 'Level 0 - Physical process'),
        ('1', 'Level 1 - Basic control'),
        ('2', 'Level 2 - Supervisory control'),
        ('3', 'Level 3 - Site operations'),
        ('3.5', 'Level 3.5 - OT DMZ'),
        ('4', 'Level 4 - Enterprise systems'),
        ('5', 'Level 5 - External networks'),
    ], validators=[DataRequired()])

    zone = SelectField('Security zone', choices=[
        ('', 'Select a zone'),
        ('Safety Zone', 'Safety Zone'),
        ('Cell/Area Zone', 'Cell/Area Zone'),
        ('Supervisory Control Zone', 'Supervisory Control Zone'),
        ('Site Operations Zone', 'Site Operations Zone'),
        ('OT DMZ', 'OT DMZ'),
        ('Enterprise Zone', 'Enterprise Zone'),
        ('External Zone', 'External Zone'),
    ], validators=[DataRequired()])

    purpose = StringField('Why is this asset connected?', validators=[DataRequired(), Length(max=250)])
    submit = SubmitField('Save network details')


class ManufacturingCellForm(FlaskForm):
    code = StringField('Cell code', validators=[DataRequired(), Length(max=100)])
    submit = SubmitField('Add cell')

