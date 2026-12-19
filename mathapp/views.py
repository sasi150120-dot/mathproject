from django.shortcuts import render

def areaposition(request):
    context = {}
    context['area'] = '0'
    context['r'] = '0'
    context['h'] = '0'

    if request.method == 'POST':
        r = request.POST.get('radius', '0')
        h = request.POST.get('height', '0')
        area = 2 * 3.14 * int(r) * int(r) + 2 * 3.14 * int(r) * int(h)
        context['area'] = area
        context['r'] = r
        context['h'] = h

    return render(request, 'math.html', context)