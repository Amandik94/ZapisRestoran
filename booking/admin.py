from django.contrib import admin
from django.contrib import admin
from .models import Table, Reservation, Images


@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ("id", "number", "x", "y")
    search_fields = ("number",)


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "table", "date", "time", "created")
    list_filter = ("date", "table")
    
@admin.register(Images)
class ImagesAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "image")