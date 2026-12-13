from django.contrib import admin
from django.utils.html import format_html
from .models import Department, Student, Course
class CourseInline(admin.TabularInline):
    model = Course
    extra = 1
    fields = ["name", "code", "is_active"]
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "slug",
        "created_date",
        "course_count",
    ]
    search_fields = ["name", "description"]
    prepopulated_fields = {
        "slug": ("name",)
    }
    readonly_fields = ["created_date", "modified_date"]
    inlines = [CourseInline]
    @admin.display(description="Number of Courses")
    def course_count(self, obj):
        return obj.courses.count()
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = [
        "first_name",
        "last_name",
        "student_number",
        "email",
        "status",
    ]
    search_fields = [
        "first_name",
        "last_name",
        "student_number",
        "email",
    ]
    list_filter = ["status", "created_date"]
    date_hierarchy = "created_date" 
    ordering = ["last_name", "first_name"]
    readonly_fields = ["created_date", "modified_date"]
    fieldsets = (
        ("Personal Information", {
            "fields": (
                "first_name",
                "last_name",
                "email",
                "phone",
            )
        }),
        ("Academic Information", {
            "fields": (
                "student_number",
                "status",
            )
        }),
        ("System Information", {
            "fields": (
                "created_date",
                "modified_date",
            ),
            "classes": ("collapse",),
        }),
    )
    actions = ["graduate_students"]
    @admin.action(description="Graduate selected students")
    def graduate_students(self, request, queryset):
        updated = queryset.update(status="graduated")
        self.message_user(
            request,
            f"{updated} students graduated successfully."
        )
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "code",
        "department",
        "display_status",
    ]

    search_fields = [
        "name",
        "code",
        "department__name",
    ]
    list_filter = ["is_active", "department"]
    readonly_fields = ["created_date"]
    filter_horizontal = ["students"]
    @admin.display(description="Status")
    def display_status(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="color: {};">{}</span>',
                "green",
                "Active"
            )
        return format_html(
            '<span style="color: {};">{}</span>',
            "orange",
            "Inactive"
        )