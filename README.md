# Multistep Contact Form

A Django web application that demonstrates a multistep contact form using Django Formtools.

## Features

- **Multistep Form Wizard**: Collects contact information in two steps
  - Step 1: Subject and sender email
  - Step 2: Message content
- **Session-based Wizard**: Uses Django Formtools SessionWizardView for form persistence
- **Clean Templates**: Separate HTML templates for each step and completion page

## Requirements

- Python 3.10+
- Django 5.2.12
- Django Formtools 2.5.1

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd multistep
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Start the development server:
   ```bash
   python manage.py runserver
   ```

6. Open your browser and navigate to `http://127.0.0.1:8000/contact/`

## Usage

1. Navigate to the contact form at `/contact/`
2. Fill in the subject and your email address in Step 1
3. Click "Next" to proceed to Step 2
4. Enter your message in Step 2
5. Click "Submit" to complete the form
6. View the submitted data on the confirmation page

## Project Structure

```
multistep/
├── contact/                 # Contact app
│   ├── forms.py            # Form definitions (ContactForm1, ContactForm2)
│   ├── views.py            # ContactWizard view using SessionWizardView
│   ├── urls.py             # URL patterns for contact app
│   └── templates/contact/  # Templates for form steps
├── templates/
│   ├── done.html           # Completion page template
│   └── contact/
│       ├── step1.html      # Step 1 template
│       └── step2.html      # Step 2 template
├── multistep/              # Main project directory
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── manage.py               # Django management script
├── db.sqlite3              # SQLite database
└── env/                    # Virtual environment
```

## Technologies Used

- **Django**: Web framework
- **Django Formtools**: For multistep form functionality
- **HTML/CSS**: Frontend templates
- **SQLite**: Database (development)

## Development

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests (if any)
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).</content>
<parameter name="filePath">/home/hermann/backend_exercices/multistep/README.md