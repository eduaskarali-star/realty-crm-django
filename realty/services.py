from .models import Property


def match_properties_for_application(application):
    queryset = Property.objects.filter(
        status=Property.Status.AVAILABLE,
        deal_type=application.deal_type,
        price__lte=application.max_budget,
        rooms__gte=application.min_rooms,
    )
    if application.property_type:
        queryset = queryset.filter(property_type=application.property_type)
    return queryset.order_by("price")