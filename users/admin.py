from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from users.models import User,Author

# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('email','first_name','last_name','is_active')
    
    fieldsets = (
        (None,{'fields':('email','password')}),
        ('Personal Info',{'fields' : ('first_name','last_name')}),
        ('Permissions',{'fields' : ('is_active','is_staff','is_superuser','groups','user_permissions')}),
        ('Important Dates',{'fields' : ('last_login','date_joined')}),
    )
    
    add_fieldsets = (
        (None,{
            'classes': ('wide',),
            'fields' : ('email','password1','password2','is_staff','is_active')
        }),
    )
    
    search_fields = ('email',)
    ordering = ['email']
    
class CustomAuthorAdmin(admin.ModelAdmin):
    model = Author
    list_display = ['name','created_at']
    
admin.site.register(Author,CustomAuthorAdmin)