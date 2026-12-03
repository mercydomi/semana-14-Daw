from django.core.management.base import BaseCommand
from catalog.models import Category,Product
class Command(BaseCommand):
 def handle(self,*args,**opts):
  tech,_=Category.objects.get_or_create(name='Tecnología',defaults={'description':'Productos tecnológicos'})
  Product.objects.update_or_create(name='Teclado mecánico',defaults={'description':'Teclado de demostración','price':'199.90','stock':20,'category':tech})
  self.stdout.write(self.style.SUCCESS('Datos demo creados/actualizados.'))
