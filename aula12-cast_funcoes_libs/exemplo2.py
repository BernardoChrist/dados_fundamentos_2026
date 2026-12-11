python = {"Ana", "Bruno", "Carlos", "Daniel"}
ia = {"Calors", "Daniel", "Eduardo", "Fernanda"}
web = {"Ana", "Carlos", "Gabriel", "Helena"}

#Quem participou de pelo menos um dos minicursos
#podemos utilizar o union para juntar todos e excluir duplicatas
print(python.union(ia).union(web))
#da forma debaixo também funciona
print(python | ia | web)

#Quem participou dos três minicursos
#vamos utilizar a interseção
print(python.intersection(ia).intersection(web))
print(python & ia & web)

#Quem participou somento do curso de web
print(web.difference(ia).difference(python))
print(web - ia - python)

#Quantas pessoas participaram dos cursos
print(len(python | ia | web))