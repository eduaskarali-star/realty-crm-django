from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from .forms import PropertyForm
from .models import Property


@login_required
def catalog_view(request):
    properties = Property.objects.filter(status=Property.Status.AVAILABLE)

    deal_type = request.GET.get("deal_type", "")
    property_type = request.GET.get("property_type", "")
    min_price = request.GET.get("min_price", "")
    max_price = request.GET.get("max_price", "")

    if deal_type:
        properties = properties.filter(deal_type=deal_type)
    if property_type:
        properties = properties.filter(property_type=property_type)
    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)

    context = {
        "properties": properties,
        "deal_type": deal_type,
        "property_type": property_type,
        "min_price": min_price,
        "max_price": max_price,
    }
    return render(request, "realty/catalog.html", context)


@login_required
def property_detail_view(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    return render(request, "realty/property_detail.html", {"property": prop})


@login_required
def property_edit_view(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    if request.method == "POST":
        form = PropertyForm(request.POST, request.FILES, instance=prop)
        if form.is_valid():
            form.save()
            return redirect("realty:crm_dashboard")
    else:
        form = PropertyForm(instance=prop)
    return render(
        request,
        "realty/property_form.html",
        {"form": form, "property": prop},
    )


@login_required
def crm_dashboard_view(request):
    prop_form = PropertyForm()

    if request.method == "POST":
        prop_form = PropertyForm(request.POST, request.FILES)
        if prop_form.is_valid():
            prop_form.save()
            return redirect("realty:crm_dashboard")

    all_properties = Property.objects.all()
    active_properties = all_properties.filter(status=Property.Status.AVAILABLE)
    total_price_sum = active_properties.aggregate(total=Sum("price"))["total"] or 0

    context = {
        "prop_form": prop_form,
        "properties": all_properties,
        "active_count": active_properties.count(),
        "total_price_sum": total_price_sum,
    }
    return render(request, "realty/crm_dashboard.html", context)