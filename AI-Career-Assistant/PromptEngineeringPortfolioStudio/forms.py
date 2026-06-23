from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField, IntegerField, URLField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional

class RegisterForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(max=128)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=255)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField('Confirm', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ProfileForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(max=128)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=255)])
    phone = StringField('Phone Number', validators=[Optional(), Length(max=20)])
    linkedin = StringField('LinkedIn URL', validators=[Optional(), Length(max=255)])
    github = StringField('GitHub URL', validators=[Optional(), Length(max=255)])
    college = StringField('College Name', validators=[Optional(), Length(max=255)])
    degree = StringField('Degree', validators=[Optional(), Length(max=128)])
    graduation_year = IntegerField('Graduation Year', validators=[Optional()])
    submit = SubmitField('Update Profile')

class SkillForm(FlaskForm):
    skill_name = StringField('Skill', validators=[DataRequired(), Length(max=128)])
    proficiency = SelectField('Proficiency', choices=[('Beginner', 'Beginner'), ('Intermediate', 'Intermediate'), ('Advanced', 'Advanced')])
    submit = SubmitField('Add Skill')

class ProjectForm(FlaskForm):
    title = StringField('Project Title', validators=[DataRequired(), Length(max=255)])
    category = StringField('Category', validators=[Optional(), Length(max=64)])
    description = TextAreaField('Description', validators=[Optional()])
    technologies = StringField('Technologies Used', validators=[Optional(), Length(max=255)])
    submit = SubmitField('Add Project')

class AchievementForm(FlaskForm):
    achievement_type = SelectField('Achievement Type', choices=[
        ('Certification', 'Certification'),
        ('Internship', 'Internship'),
        ('Hackathon', 'Hackathon'),
        ('Course', 'Course'),
        ('Award', 'Award')
    ])
    title = StringField('Title', validators=[DataRequired(), Length(max=255)])
    description = TextAreaField('Description', validators=[Optional()])
    submit = SubmitField('Add Achievement')

class PromptForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=255)])
    category = SelectField('Category', choices=[
        ('Content Writing','Content Writing'),('Coding','Coding'),('Business','Business'),
        ('Marketing','Marketing'),('Education','Education'),('Research','Research'),('Productivity','Productivity')
    ])
    prompt_text = TextAreaField('Prompt', validators=[DataRequired()])
    submit = SubmitField('Save')

class AssistantForm(FlaskForm):
    prompt_text = TextAreaField('Prompt Idea', validators=[Optional()])
    category = SelectField('Category', choices=[
        ('General','General'),('Content Writing','Content Writing'),('Coding','Coding'),
        ('Business','Business'),('Marketing','Marketing'),('Education','Education'),
        ('Research','Research'),('Productivity','Productivity'),('Career','Career')
    ], default='General')
    audience = StringField('Audience', validators=[Optional(), Length(max=255)])
    tone = StringField('Tone', validators=[Optional(), Length(max=128)])
    word_count = StringField('Word Count', validators=[Optional(), Length(max=64)])
    output_format = StringField('Output Format', validators=[Optional(), Length(max=128)])
    submit = SubmitField('Generate Assistance')

class VersionForm(FlaskForm):
    prompt_text = TextAreaField('Version Text', validators=[DataRequired()])
    notes = TextAreaField('Notes')
    submit = SubmitField('Save Version')
