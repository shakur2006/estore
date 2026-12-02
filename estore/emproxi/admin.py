from django.contrib import admin
from .models import *
from django.contrib.auth.models import User
# Register your models here.


admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(Profile)


# ----- Mx Profile Info and User Info ----- #
class ProfileInline(admin.StackedInline):
    model =Profile

class UserAdmin(admin.ModelAdmin):
    model = User
    fields = ['username', 'email', 'first_name', 'last_name']
    inlines = [ProfileInline]


# ----- Unregiister the default User admin and register the new UserAdmin
admin.site.unregister(User)


# ----- regiter the new User admin
admin.site.register(User, UserAdmin)