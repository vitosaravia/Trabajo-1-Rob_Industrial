import numpy as np
import math
from sympy import *

np.set_printoptions(suppress=True)


def cinematica_inversa_7gl(largos = list, angulos = list):

  #Son 7 grados de libertad

  th_1 = Symbol('theta1')
  th_2 = Symbol('theta2')
  th_3 = Symbol('theta3')
  th_4 = Symbol('theta4')
  th_5 = Symbol('theta5')
  th_6 = Symbol('theta6')
  th_7 = Symbol('theta7')

  l1 = Symbol("l1")
  l2 = Symbol("l2")
  l3 = Symbol("l3")
  l4 = Symbol("l4")
  l5 = Symbol("l5")
  l6 = Symbol("l6")
  l7 = Symbol("l7")

  #estoy trabajando en 2d entonces solo tengo una matriz de rotacion y traslacion en x e y
  T1 = Matrix([
                [cos(th_1), -sin(th_1), 0, l1*cos(th_1)],
                [sin(th_1), cos(th_1), 0, l1*sin(th_1)],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
              ])

  T2 = Matrix([
                [cos(th_2), -sin(th_2), 0, l2*cos(th_2)],
                [sin(th_2), cos(th_2), 0, l2*sin(th_2)],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
              ])

  T3 = Matrix([
                [cos(th_3), -sin(th_3), 0, l3*cos(th_3)],
                [sin(th_3), cos(th_3), 0, l3*sin(th_3)],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
              ])

  T4 = Matrix([
                [cos(th_4), -sin(th_4), 0, l4*cos(th_4)],
                [sin(th_4), cos(th_4), 0, l4*sin(th_4)],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
              ])

  T5 = Matrix([
                [cos(th_5), -sin(th_5), 0, l5*cos(th_5)],
                [sin(th_5), cos(th_5), 0, l5*sin(th_5)],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
              ])

  T6 = Matrix([
                [cos(th_6), -sin(th_6), 0, l6*cos(th_6)],
                [sin(th_6), cos(th_6), 0, l6*sin(th_6)],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
              ])

  T7 = Matrix([
                [cos(th_7), -sin(th_7), 0, l7*cos(th_7)],
                [sin(th_7), cos(th_7), 0, l7*sin(th_7)],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
              ])

  T = T1*T2*T3*T4*T5*T6*T7

  x = T[3]
  y = T[7]

  #Necesito encontrar la Matriz Jacobiana
  # Jacobiana traslacional 7x2 respecto a [th_1, th_2, th_3]
  p = Matrix([x, y])
  q = Matrix([th_1, th_2, th_3, th_4, th_5, th_6,th_7])
  J = p.jacobian(q)

  """print("J_00 = ", J[0,0])
  print("\n")
  print("J_01 = ", J[0,1])
  print("\n")
  print("J_02 = ", J[0,2])
  print("\n")
  print("J_03 = ", J[0,3])
  print("\n")
  print("J_04 = ", J[0,4])
  print("\n")
  print("J_05 = ", J[0,5])
  print("\n")
  print("J_06 = ", J[0,6])
  print("\n")
  print("J_10 = ", J[1,0])
  print("\n")
  print("J_11 = ", J[1,1])
  print("\n")
  print("J_12 = ", J[1,2])
  print("\n")
  print("J_13 = ", J[1,3])
  print("\n")
  print("J_14 = ", J[1,4])
  print("\n")
  print("J_15 = ", J[1,5])
  print("\n")
  print("J_16 = ", J[1,6])
  print("\n")"""

  #si l1 y l2 no cambian por lo que voy a cambiar la definicion

  x = x.subs("l1", largos[0])
  x = x.subs("l2", largos[1])
  x = x.subs("l3", largos[2])
  x = x.subs("l4", largos[3])
  x = x.subs("l5", largos[4])
  x = x.subs("l6", largos[5])
  x = x.subs("l7", largos[6])

  y = y.subs("l1", largos[0])
  y = y.subs("l2", largos[1])
  y = y.subs("l3", largos[2])
  y = y.subs("l4", largos[3])
  y = y.subs("l5", largos[4])
  y = y.subs("l6", largos[5])
  y = y.subs("l7", largos[6])

  #ahora ejecuto nuevamente el Jacobiano

  p = Matrix([x, y])
  q = Matrix([th_1, th_2, th_3, th_4, th_5, th_6,th_7])
  J = p.jacobian(q)

#ahora vamos a sustituir los angulos

  x_test = x.subs(th_1, math.radians(angulos[0]))
  x_test = x_test.subs(th_2, math.radians(angulos[1]))
  x_test = x_test.subs(th_3, math.radians(angulos[2]))
  x_test = x_test.subs(th_4, math.radians(angulos[3]))
  x_test = x_test.subs(th_5, math.radians(angulos[4]))
  x_test = x_test.subs(th_6, math.radians(angulos[5]))
  x_test = x_test.subs(th_7, math.radians(angulos[6]))

  y_test = y.subs(th_1, math.radians(angulos[0]))
  y_test = y_test.subs(th_2, math.radians(angulos[1]))
  y_test = y_test.subs(th_3, math.radians(angulos[2]))
  y_test = y_test.subs(th_4, math.radians(angulos[3]))
  y_test = y_test.subs(th_5, math.radians(angulos[4]))
  y_test = y_test.subs(th_6, math.radians(angulos[5]))
  y_test = y_test.subs(th_7, math.radians(angulos[6]))

  #print(x_test)
  #print(y_test)

  #interpreta el resultado, esta correcto.
  J_00 = J[0,0]
  J_01 = J[0,1]
  J_02 = J[0,2]
  J_03 = J[0,3]
  J_04 = J[0,4]
  J_05 = J[0,5]
  J_06 = J[0,6]
  J_10 = J[1,0]
  J_11 = J[1,1]
  J_12 = J[1,2]
  J_13 = J[1,3]
  J_14 = J[1,4]
  J_15 = J[1,5]
  J_16 = J[1,6]

  J_00 = J_00.subs(th_1, math.radians(angulos[0]))
  J_00 = J_00.subs(th_2, math.radians(angulos[1]))
  J_00 = J_00.subs(th_3, math.radians(angulos[2]))
  J_00 = J_00.subs(th_4, math.radians(angulos[3]))
  J_00 = J_00.subs(th_5, math.radians(angulos[4]))
  J_00 = J_00.subs(th_6, math.radians(angulos[5]))
  J_00 = J_00.subs(th_7, math.radians(angulos[6]))

  J_01 = J_01.subs(th_1, math.radians(angulos[0]))
  J_01 = J_01.subs(th_2, math.radians(angulos[1]))
  J_01 = J_01.subs(th_3, math.radians(angulos[2]))
  J_01 = J_01.subs(th_4, math.radians(angulos[3]))
  J_01 = J_01.subs(th_5, math.radians(angulos[4]))
  J_01 = J_01.subs(th_6, math.radians(angulos[5]))
  J_01 = J_01.subs(th_7, math.radians(angulos[6]))

  J_02 = J_02.subs(th_1, math.radians(angulos[0]))
  J_02 = J_02.subs(th_2, math.radians(angulos[1]))
  J_02 = J_02.subs(th_3, math.radians(angulos[2]))
  J_02 = J_02.subs(th_4, math.radians(angulos[3]))
  J_02 = J_02.subs(th_5, math.radians(angulos[4]))
  J_02 = J_02.subs(th_6, math.radians(angulos[5]))
  J_02 = J_02.subs(th_7, math.radians(angulos[6]))

  J_03 = J_03.subs(th_1, math.radians(angulos[0]))
  J_03 = J_03.subs(th_2, math.radians(angulos[1]))
  J_03 = J_03.subs(th_3, math.radians(angulos[2]))
  J_03 = J_03.subs(th_4, math.radians(angulos[3]))
  J_03 = J_03.subs(th_5, math.radians(angulos[4]))
  J_03 = J_03.subs(th_6, math.radians(angulos[5]))
  J_03 = J_03.subs(th_7, math.radians(angulos[6]))

  J_04 = J_04.subs(th_1, math.radians(angulos[0]))
  J_04 = J_04.subs(th_2, math.radians(angulos[1]))
  J_04 = J_04.subs(th_3, math.radians(angulos[2]))
  J_04 = J_04.subs(th_4, math.radians(angulos[3]))
  J_04 = J_04.subs(th_5, math.radians(angulos[4]))
  J_04 = J_04.subs(th_6, math.radians(angulos[5]))
  J_04 = J_04.subs(th_7, math.radians(angulos[6]))

  J_05 = J_05.subs(th_1, math.radians(angulos[0]))
  J_05 = J_05.subs(th_2, math.radians(angulos[1]))
  J_05 = J_05.subs(th_3, math.radians(angulos[2]))
  J_05 = J_05.subs(th_4, math.radians(angulos[3]))
  J_05 = J_05.subs(th_5, math.radians(angulos[4]))
  J_05 = J_05.subs(th_6, math.radians(angulos[5]))
  J_05 = J_05.subs(th_7, math.radians(angulos[6]))

  J_06 = J_06.subs(th_1, math.radians(angulos[0]))
  J_06 = J_06.subs(th_2, math.radians(angulos[1]))
  J_06 = J_06.subs(th_3, math.radians(angulos[2]))
  J_06 = J_06.subs(th_4, math.radians(angulos[3]))
  J_06 = J_06.subs(th_5, math.radians(angulos[4]))
  J_06 = J_06.subs(th_6, math.radians(angulos[5]))
  J_06 = J_06.subs(th_7, math.radians(angulos[6]))

  J_10 = J_10.subs(th_1, math.radians(angulos[0]))
  J_10 = J_10.subs(th_2, math.radians(angulos[1]))
  J_10 = J_10.subs(th_3, math.radians(angulos[2]))
  J_10 = J_10.subs(th_4, math.radians(angulos[3]))
  J_10 = J_10.subs(th_5, math.radians(angulos[4]))
  J_10 = J_10.subs(th_6, math.radians(angulos[5]))
  J_10 = J_10.subs(th_7, math.radians(angulos[6]))

  J_11 = J_11.subs(th_1, math.radians(angulos[0]))
  J_11 = J_11.subs(th_2, math.radians(angulos[1]))
  J_11 = J_11.subs(th_3, math.radians(angulos[2]))
  J_11 = J_11.subs(th_4, math.radians(angulos[3]))
  J_11 = J_11.subs(th_5, math.radians(angulos[4]))
  J_11 = J_11.subs(th_6, math.radians(angulos[5]))
  J_11 = J_11.subs(th_7, math.radians(angulos[6]))

  J_12 = J_12.subs(th_1, math.radians(angulos[0]))
  J_12 = J_12.subs(th_2, math.radians(angulos[1]))
  J_12 = J_12.subs(th_3, math.radians(angulos[2]))
  J_12 = J_12.subs(th_4, math.radians(angulos[3]))
  J_12 = J_12.subs(th_5, math.radians(angulos[4]))
  J_12 = J_12.subs(th_6, math.radians(angulos[5]))
  J_12 = J_12.subs(th_7, math.radians(angulos[6]))

  J_13 = J_13.subs(th_1, math.radians(angulos[0]))
  J_13 = J_13.subs(th_2, math.radians(angulos[1]))
  J_13 = J_13.subs(th_3, math.radians(angulos[2]))
  J_13 = J_13.subs(th_4, math.radians(angulos[3]))
  J_13 = J_13.subs(th_5, math.radians(angulos[4]))
  J_13 = J_13.subs(th_6, math.radians(angulos[5]))
  J_13 = J_13.subs(th_7, math.radians(angulos[6]))

  J_14 = J_14.subs(th_1, math.radians(angulos[0]))
  J_14 = J_14.subs(th_2, math.radians(angulos[1]))
  J_14 = J_14.subs(th_3, math.radians(angulos[2]))
  J_14 = J_14.subs(th_4, math.radians(angulos[3]))
  J_14 = J_14.subs(th_5, math.radians(angulos[4]))
  J_14 = J_14.subs(th_6, math.radians(angulos[5]))
  J_14 = J_14.subs(th_7, math.radians(angulos[6]))

  J_15 = J_15.subs(th_1, math.radians(angulos[0]))
  J_15 = J_15.subs(th_2, math.radians(angulos[1]))
  J_15 = J_15.subs(th_3, math.radians(angulos[2]))
  J_15 = J_15.subs(th_4, math.radians(angulos[3]))
  J_15 = J_15.subs(th_5, math.radians(angulos[4]))
  J_15 = J_15.subs(th_6, math.radians(angulos[5]))
  J_15 = J_15.subs(th_7, math.radians(angulos[6]))

  J_16 = J_16.subs(th_1, math.radians(angulos[0]))
  J_16 = J_16.subs(th_2, math.radians(angulos[1]))
  J_16 = J_16.subs(th_3, math.radians(angulos[2]))
  J_16 = J_16.subs(th_4, math.radians(angulos[3]))
  J_16 = J_16.subs(th_5, math.radians(angulos[4]))
  J_16 = J_16.subs(th_6, math.radians(angulos[5]))
  J_16 = J_16.subs(th_7, math.radians(angulos[6]))


  #Ahora voy con la inversa

  J_calculada = np.asarray([[J_00, J_01, J_02, J_03, J_04, J_05, J_06], [J_10, J_11, J_12, J_13, J_14, J_15, J_16]], dtype="float")
  print(J_calculada)

  J_inv = np.linalg.pinv(J_calculada)
  delta_c = np.array([5.0, 0]) #delta c es cuanto quiero ir variando, a la ubicacion que quiero llegar, cuanto mas grande el delta c, mayor es el error
  delta_s = J_inv.dot(delta_c)
  #print(delta_s) #delta s es la variacion en angulos de Euler


  return J

  cinematica_inversa_7gl([200, 200, 200, 200, 200, 200, 200], [0, 0, 0, 0, 0, 0, 0])