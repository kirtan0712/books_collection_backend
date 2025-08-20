from django.contrib import admin
from django.contrib.auth.models import User as DjangoUser
from .models import User
from rest_framework_simplejwt.token_blacklist.models import OutstandingToken, BlacklistedToken

# Register your custom User model
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'age', 'city', 'mobile_no', 'password')

# Safe function to unregister and re-register models
def safe_register(model, admin_class):
    try:
        admin.site.unregister(model)
    except admin.sites.NotRegistered:
        pass
    admin.site.register(model, admin_class)

# Custom admin for Django User
class DjangoUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'first_name', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name')

# Custom admin for JWT token models
class OutstandingTokenAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'jti', 'created_at', 'expires_at')
    list_filter = ('created_at', 'expires_at')
    search_fields = ('user__username', 'jti')

class BlacklistedTokenAdmin(admin.ModelAdmin):
    list_display = ('id', 'token', 'blacklisted_at')
    list_filter = ('blacklisted_at',)
    search_fields = ('token__jti',)

# Register models safely
safe_register(DjangoUser, DjangoUserAdmin)
safe_register(OutstandingToken, OutstandingTokenAdmin)
safe_register(BlacklistedToken, BlacklistedTokenAdmin)