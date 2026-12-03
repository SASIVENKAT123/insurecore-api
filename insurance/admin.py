

# Register your models here.
from django.contrib import admin
from .models import InsurancePlan, Policy


# admin.site.register(InsurancePlan)
# admin.site.register(Policy)

@admin.register(InsurancePlan)
class InsurancePlanAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'premium',
        'coverage_amount',
        'duration_months',
        'is_active'
    )

    list_filter = ('is_active',)

    search_fields = ('name','description')

    ordering = ('name',)



@admin.register(Policy)
class PolicyAdmin(admin.ModelAdmin):
    list_display=(
        'id',
        'policy_number',
        'user',
        'plan',
        'status',
        'start_date',
        'end_date',
        'created_at'
    )

    list_filters=('status','created_at','plan')

    search_fields = (
        'policy_number',
        'user__username',
        'user__email',
        'plan_name'
    )

    ordering=('created_at',)