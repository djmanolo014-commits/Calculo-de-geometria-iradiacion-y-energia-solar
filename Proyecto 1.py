from math import sin, cos, radians, asin, degrees, atan2
import matplotlib.pyplot as plt
from numpy import arange, round
from pandas import DataFrame

#latitud y longitud
lat = 6 + 15/60 #
lon = -75 - 34/60
lat_rad = radians(lat)

#dia 
n = 42

#datos del panel
area = 4  # metros cuadrados
eficiencia = 0.18  # 18%
inclinacion = radians(20)      # inclinación del panel
az_panel = radians(0)    # azimuth del panel 
cons_sol = 1367 # constante solar 

#Listas para almacenar resultados
horas = list(arange(5, 20, 1))
irr_global_list = []
irradiancia_total_list = []
energia_por_intervalo = []
energia_diaria = 0
sunangle = []

for hora in horas:
    #calcular la declinacion solar
    dec = -23.45 * cos(radians((360/365)*(n + 10)))
    dec_rad = radians(dec)

    #caclular LST
    B = radians((360/365) * (n - 81))
    eot = 9.87 * sin(2*B) - 7.53 * cos(B) - 1.5 * sin(B)
    LST = hora + ((-75 - lon)/15) + (eot/60)

    #calcular angulo de latitud
    H = radians((LST - 12) * 15) #Angulo horario
    sin_alpha = sin(dec_rad) * sin(lat_rad) + cos(dec_rad) * cos(lat_rad) * cos(H) #Formula para hallar el angulo de altitud
    alpha_rad = asin(sin_alpha) #seno inverso para hallar alpha
    alpha_gra = degrees(alpha_rad) #de radianes a grados
    sunangle.append(round(alpha_gra,2)) #agregar a la lista

    #cacular angulo de azimuth
    sin_Az = -cos(dec_rad) * sin(H)
    cos_Az = (sin(dec_rad) - sin(lat_rad) * sin(alpha_rad)) / (cos(lat_rad) * cos(alpha_rad))
    azimuth_rad = atan2(sin_Az, cos_Az) #tangente inverso
    azimuth_gra = degrees(azimuth_rad) #de radianes a grados
    
    # Estimar irradiancia global (cielo claro)
    Ec = 1 + 0.033 * cos(radians((360 * n) / 365))
    irr_global = cons_sol * Ec * sin_alpha if sin_alpha > 0 else 0

    # Estimar irradiancia difusa y directa
    difusa = 0.2 * irr_global #irradiancia difusa
    directa = (irr_global - difusa) / sin_alpha if sin_alpha > 0 else 0 #irradiancia directa
    
    #angulo de incidencia entre el sol y el panel
    cos_theta = (sin(dec_rad) * sin(lat_rad) * cos(inclinacion)
                 - sin(dec_rad) * cos(lat_rad) * sin(inclinacion) * cos(az_panel)
                 + cos(dec_rad) * cos(lat_rad) * cos(inclinacion) * cos(H)
                 + cos(dec_rad) * sin(lat_rad) * sin(inclinacion) * cos(az_panel) * cos(H)
                 + cos(dec_rad) * sin(inclinacion) * sin(az_panel) * sin(H))
    
    if cos_theta < 0:
        cos_theta = 0

    # Irradiancia sobre panel inclinado
    irr_dir = directa * cos_theta #irradiacion directa sobre panel
    irr_dif = difusa * (1 + cos(inclinacion)) / 2 #irradiacion difusa sobre panel
    irr_total = irr_dir + irr_dif #irradiancia directa mas la difusa

    # Guardar resultados
    irr_global_list.append(irr_global) #agregar a la lista irradiancia global
    irradiancia_total_list.append(round(irr_total, 2)) #agregar a la lista irradiancia total
    
    #calculo de la energia 
    energia_hora = irr_total * area * eficiencia * 1 #formula para la energia
    energia_por_intervalo.append(round(energia_hora, 2)) #agregar la energia
    energia_diaria += energia_hora
    
# Grafica 1
plt.plot(horas, energia_por_intervalo  , label='Energia panel')
plt.plot(horas, irradiancia_total_list , label='irradiancia Panel Inclinado')
plt.xlabel('Hora del día')
plt.ylabel('Irradiancia (W/m²)')
plt.title('Irradiancia solar sobre panel')
plt.grid(True)
plt.legend()
plt.savefig("Irradiancia y Energia.png")

plt.figure() #separar las graficas

#Grafica 2
plt.plot(horas, sunangle  , label='angulo de altitud')
plt.xlabel('Hora del día')
plt.ylabel('angulo de altitud (grados)')
plt.title('Angulo de altitud segun la hora')
plt.legend()
plt.grid(True)
plt.savefig("Angulo latitud.png")

#TABLA CON LOS DATOS
data = {
    'hora': horas,
    'angulo altitud (grados)': sunangle,
    'irradiancia (W/m²)': irradiancia_total_list,
    'energia (Wh)': energia_por_intervalo,
}
df = DataFrame(data)

fig, ax = plt.subplots(facecolor='red',figsize=(5, 1))
ax.axis('off')
tabla = ax.table(cellText=df.values, colLabels=df.columns, loc='center', cellLoc='center', colLoc='center')

tabla.auto_set_font_size(False)
tabla.set_fontsize(12)
tabla.scale(2, 1.5)
plt.savefig('tabla.png', dpi=1200, bbox_inches='tight')