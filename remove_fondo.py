#quitar fondo de las fotos
#jpeg a png


from rembg import remove
from PIL import Imagen

input_path= 'cgloth.jpeg'
output_path='cglot.png'

inp=imagen.open(inputh_path)
output = remove(inp)

#como la guarda
outputh.save(output_path)
Imagen.open('cglot.png')

