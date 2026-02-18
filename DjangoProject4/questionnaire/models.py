from django.db import models
from projects.models import Projects

# Create your models here.
ANSWER_SCALE = [
    (0, 'Strongly Disagree'),
    (1, 'Disagree'),
    (2, 'Neutral'),
    (3, 'Agree'),
    (4, 'Strongly Agree'),
]

class Questionnaire(models.Model):
    project = models.ForeignKey('projects.Projects', on_delete=models.CASCADE, related_name='questionnaires')
    question_id = models.CharField(max_length=250)
    created_at = models.DateTimeField(auto_now_add=True)
    q1_content_relevance = models.IntegerField(choices=ANSWER_SCALE)
    q2_content_spelling = models.IntegerField(choices=ANSWER_SCALE)
    q3_website_function = models.IntegerField(choices=ANSWER_SCALE)
    q4_response_time = models.IntegerField(choices=ANSWER_SCALE)
    q5_structure_navigation = models.IntegerField(choices=ANSWER_SCALE)
    q6_usability_help = models.IntegerField(choices=ANSWER_SCALE)
    q7_information_navigability = models.IntegerField(choices=ANSWER_SCALE)
    q8_page_load_performance = models.IntegerField(choices=ANSWER_SCALE)
    q9_mobile_accessibility = models.IntegerField(choices=ANSWER_SCALE)
    q10_information_security = models.IntegerField(choices=ANSWER_SCALE)

    total_score = models.IntegerField(default=0)
    percentage = models.FloatField(default=0.0)
    evaluation = models.CharField(max_length=250, default="")

    def compute_total_score(self):
        return sum([
            self.q1_content_relevance,
            self.q2_content_spelling,
            self.q3_website_function,
            self.q4_response_time,
            self.q5_structure_navigation,
            self.q6_usability_help,
            self.q7_information_navigability,
            self.q8_page_load_performance,
            self.q9_mobile_accessibility,
            self.q10_information_security,
        ])

    def compute_percentage(self,score):
        return (score/40) * 100

    def compute_evaluation(self, percentage):
        if percentage < 60:
            return "Website requires work."
        elif 60 <= percentage < 80:
            return "On the right track."
        else:
            return "Quality of website is excellent"

    def save(self , *args, **kwargs):
        self.total_score = self.compute_total_score()
        self.percentage = self.compute_percentage(self.total_score)
        self.evaluation = self.compute_evaluation(self.percentage)
        super().save(*args, **kwargs)