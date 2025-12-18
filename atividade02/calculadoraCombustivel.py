distancia = 300;
gasolina = 25;

def calGasolMedia(distancia, gasolina):
  res = gasolina / distancia;
  return res;

mediaGasol = calGasolMedia(distancia, gasolina);
roundGasol = round(mediaGasol, 2);

print(f"Corrida percorrida: {distancia}km\nGasolina: {gasolina}l\nMédia de consumo: {roundGasol:,.2f}km/l");