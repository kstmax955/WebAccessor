from django import forms
from .models import Questionnaire

class QuestionnaireForm(forms.ModelForm):
    class Meta:
        model = Questionnaire
        fields = [
            'q1_content_relevance',
            'q2_content_spelling',
            'q3_website_function',
            'q4_response_time',
            'q5_structure_navigation',
            'q6_usability_help',
            'q7_information_navigability',
            'q8_page_load_performance',
            'q9_mobile_accessibility',
            'q10_information_security',
        ]
        widgets = {
            field: forms.RadioSelect()
            for field in fields if field != 'question_id'

        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['q1_content_relevance'].label = 'The content is relevant to the website.'
        self.fields['q2_content_spelling'].label = 'There are no spelling or grammar mistakes on the website.'
        self.fields['q3_website_function'].label = 'The website functions work as expected.'
        self.fields['q4_response_time'].label = 'The response time is under 3 seconds.'
        self.fields['q5_structure_navigation'].label = 'The structure navigation is easy and consistent.'
        self.fields['q6_usability_help'].label = 'The help features are available when needed.'
        self.fields['q7_information_navigability'].label = 'The information is easy to find.'
        self.fields['q8_page_load_performance'].label = 'Pages load under 3 seconds.'
        self.fields['q9_mobile_accessibility'].label = 'The website is accessible on mobile and desktop.'
        self.fields['q10_information_security'].label = 'The user information is secured and protected.'