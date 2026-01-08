Escáner de Puertos Básico

Bien, este es un script muy sencillo que hice en Python para entender cómo funcionan las conexiones de red. La idea es checar si una IP tiene puertos abiertos o no.

##Qué tiene
Es puro **Python (librería `socket`, nada raro).
Revisa los puertos más comunes (80, 443, 22, etc).
Está configurado para `127.0.0.1` (mi propia compu) para no buscar problemas.

Cómo lo corro
Nada del otro mundo, solo bajas el archivo y en la terminal pones:
```bash
python scanner.py