def raiz_ecuacion_segundo_grado(a, b, c):

    from math import sqrt
    
    try:
        discriminante = b**2 - 4*a*c

        if discriminante > 0:
            x1 = (-b + sqrt(discriminante)) / (2*a)
            x2 = (-b - sqrt(discriminante)) / (2*a)
            return int(x1), int(x2)
        
        elif discriminante == 0:
            x = -b / (2*a)
            return int(x)
         
        else:
            return None

    except ZeroDivisionError:
        return None

    except:
        return "Ocurrió un error."

assert raiz_ecuacion_segundo_grado(-1, 0, 1) == (-1, 1)