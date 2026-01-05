from django.shortcuts import render

def convert_view(request):
    context = {
        'value': '',
        'conversion_type': '',
        'converted_value': None
    }

    if request.method == 'POST':
        context['value'] = request.POST.get('value')
        context['conversion_type'] = request.POST.get('conversion_type')
        if context['value'] and context['conversion_type']:
            value = float(context['value'])
            if context['conversion_type'] == 'dollar_to_rupees':
                context['converted_value'] = value * 85  # Dollar to Rupees conversion logic
            elif context['conversion_type'] == 'rupees_to_dollar':
                    context['converted_value'] = value / 85
            elif context['conversion_type'] == 'centimeter_to_feet':
                context['converted_value'] = value / 30.48
            elif context['conversion_type'] == 'kilometer_to_mile':
                context['converted_value'] = value * 0.621371
            elif context['conversion_type'] == 'pound_to_kilogram':
                context['converted_value'] = value * 0.453592
            elif context['conversion_type'] == 'fahrenheit_to_celsius':
                context['converted_value'] = (value - 32) * 5.0/9.0
    return render(request, 'convert.html', context)
