from django import template
register=template.Library()
@register.filter
def percent_width(value): return f"width: {max(0,min(100,int(value or 0)))}%;"
