from django.contrib import admin
from .models import signin, upload
# Register your models here.
from .models import VisitorIP


admin.site.register(signin)
admin.site.register(upload)


@admin.register(VisitorIP)
# Register ip Model in Admin Panel, in order to search for product.
class ipAdmin(admin.ModelAdmin):
    list_display = ('ip_address', 'timestamp',)

