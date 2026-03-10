from django.shortcuts import render
from formtools.wizard.views import SessionWizardView
from .forms import ContactForm1, ContactForm2

FORMS = [
    ('step1', ContactForm1),
    ('step2', ContactForm2),
]

TEMPLATES = {
    'step1': 'contact/step1.html',
    'step2': 'contact/step2.html',
}

class ContactWizard(SessionWizardView):
    form_list = FORMS

    def get_template_names(self):
        return [TEMPLATES[self.steps.current]]

    def done(self, form_list, **kwargs):
        return render(self.request, 'done.html', {
            'form_data': [form.cleaned_data for form in form_list],
        })