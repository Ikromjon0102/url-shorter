from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import URL
import json

def index(request):
    return render(request, 'shortener/index.html')

@csrf_exempt
def shorten_url(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            original_url = data.get('url')
            
            if not original_url:
                return JsonResponse({'error': 'URL is required'}, status=400)
            
            # Check if URL already exists
            url_obj, created = URL.objects.get_or_create(
                original_url=original_url,
                defaults={'short_code': ''}
            )
            
            return JsonResponse({
                'short_code': url_obj.short_code,
                'original_url': url_obj.original_url,
                'created': created
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

def redirect_url(request, short_code):
    url_obj = get_object_or_404(URL, short_code=short_code)
    url_obj.click_count += 1
    url_obj.save()
    return redirect(url_obj.original_url)