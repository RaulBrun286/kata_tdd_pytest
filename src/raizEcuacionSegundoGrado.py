def raiz_ecuacion_segundo_grado(a, b, c):
    try:
        discriminante = b**2 - 4*a*c

        if discriminante > 0:
            x1 = (-b + discriminante**0.5) / (2*a)
            x2 = (-b - discriminante**0.5) / (2*a)
            return x1, x2
        
        elif discriminante == 0:
            x = -b / (2*a)
            return x
         
        else:
            return None

    except ZeroDivisionError:
        return None

    except:
        return "Ocurrió un error."