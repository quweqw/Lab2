def nearest_center(value, centers):
   return min(centers, key=lambda center: abs(value - center))
