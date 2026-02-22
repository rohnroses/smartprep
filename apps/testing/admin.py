from django.contrib import admin
from .models import Subject, Topic, Question, Answer, TestAttempt, UserAnswer

class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 4 
    fields = ('text', 'is_correct')

class TopicInline(admin.TabularInline):
    model = Topic
    extra = 1
    show_change_link = True 

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'exam_time', 'slug')
    prepopulated_fields = {'slug': ('name',)} 
    inlines = [TopicInline]

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject')
    list_filter = ('subject',)
    search_fields = ('title',)

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text_preview', 'topic', 'subject_name')
    list_filter = ('topic__subject', 'topic')
    search_fields = ('text',)
    inlines = [AnswerInline]

    def text_preview(self, obj):
        return obj.text[:50]
    text_preview.short_description = 'Текст вопроса'

    def subject_name(self, obj):
        return obj.topic.subject.name
    subject_name.short_description = 'Предмет'


class UserAnswerInline(admin.TabularInline): 
    model = UserAnswer
    extra = 0
    readonly_fields = ('question', 'selected_answer')
    can_delete = False
    
    def has_add_permission(self, request, obj=None):
        return False

@admin.register(TestAttempt)
class TestAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'score', 'is_finished', 'start_time')
    list_filter = ('is_finished', 'subject', 'start_time')
    readonly_fields = ('start_time', 'end_time', 'score')
    inlines = [UserAnswerInline]

admin.site.register(UserAnswer) 