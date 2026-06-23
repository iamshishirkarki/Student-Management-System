from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from .models import CustomUser, PasswordResetRequest


class CustomUserAdmin(DefaultUserAdmin):

    fieldsets = (
        (None, {
            'fields': ('username', 'password')
        }),

        ('Personal Info', {
            'fields': ('first_name', 'last_name', 'email')
        }),

        ('Roles', {
            'fields': (
                'is_student',
                'is_teacher',
                'is_admin',
                'is_authorized',
            )
        }),

        ('Permissions', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),

        ('Important Dates', {
            'fields': (
                'last_login',
                'date_joined_date',
            )
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username',
                'email',
                'password1',
                'password2',
                'is_student',
                'is_teacher',
                'is_admin',
                'is_authorized',

            ),
        }),
    )

    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'is_student',
        'is_teacher',
        'is_admin',
        'is_authorized',
        'is_staff',
        'is_superuser',
    )

    list_filter = (
        'is_student',
        'is_teacher',
        'is_admin',
        'is_authorized',
        'is_staff',
        'is_superuser',
    )

    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )

    ordering = ('username',)

    readonly_fields = (
        'last_login',
        'date_joined_date',
    )

    def get_queryset(self, request):
        queryset = super().get_queryset(request)

        if request.user.is_superuser:
            return queryset

        return queryset.filter(is_superuser=False)


class PasswordResetRequestAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'email',
        'token',
        'created_at',
    )

    search_fields = (
        'email',
        'token',
    )

    readonly_fields = (
        'token',
        'created_at',
    )

    ordering = ('-created_at',)


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(PasswordResetRequest, PasswordResetRequestAdmin)