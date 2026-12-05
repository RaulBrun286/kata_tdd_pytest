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
         
        elif discriminante < 0:
            x1 = (-b + sqrt(-discriminante) * 1j) / (2*a)
            x2 = (-b - sqrt(-discriminante) * 1j) / (2*a)
            return int(x1), int(x2)

    except ZeroDivisionError:
        return None

    except:
        return "Ocurrió un error."