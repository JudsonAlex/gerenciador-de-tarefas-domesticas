from django import template

register = template.Library()

@register.filter
def toast_classes(tag):
    base = "toast flex items-start max-w-xs w-full p-4 rounded-md shadow-lg text-sm border animate-slide-in"
    colors = {
        'success': "bg-green-100 text-green-800 border-green-300",
        'error': "bg-red-100 text-red-800 border-red-300",
        'danger': "bg-red-100 text-red-800 border-red-300",
        'warning': "bg-yellow-100 text-yellow-800 border-yellow-300",
    }
    return f"{base} {colors.get(tag, 'bg-blue-100 text-blue-800 border-blue-300')}"
