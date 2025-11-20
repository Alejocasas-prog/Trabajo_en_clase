CONTRIBUTING — Flujo de Git y GitHub (ejemplos explicados)

En este archivo se documentan los comandos obligatorios del taller con explicación y ejemplos. Ajusta `master` por `main` si corresponde.

Comandos obligatorios (explicación y ejemplo)

- git init
  Inicializa un nuevo repositorio Git local en la carpeta actual. Crea la carpeta .git.
  Ejemplo: $ git init -> Mensaje: Initialized empty Git repository in ...

- git add .
  Agrega todos los archivos (nuevos o modificados) al área de preparación (staging area) listos para commit.
  Ejemplo: $ git add .

- git reset .
  Quita archivos del área de preparación sin modificar los archivos en el directorio de trabajo.
  Ejemplo: $ git reset .

- git commit
  Registra un snapshot (commit) de los archivos en el área de preparación. Usualmente con -m "mensaje".
  Ejemplo: $ git commit -m "Inicial: estructura del proyecto y README"

- git checkout -- .
  Descarta cambios locales no confirmados en todos los archivos del directorio de trabajo.
  Ejemplo: $ git checkout -- .

- git log
  Muestra el historial de commits.
  Ejemplo: $ git log --oneline

- git commit --amend
  Modifica el último commit.
  Ejemplo: $ git commit --amend -m "Mejor mensaje para el commit inicial"

- git checkout -b rama-heroes
  Crea y se mueve a una nueva rama llamada 'rama-heroes'.

- git checkout master
  Cambia a la rama 'master' (o 'main').

- git merge rama-heroes
  Fusiona la rama indicada en la rama actual.

- git branch -d rama-heroes
  Elimina la rama local si fue fusionada.

- git push
  Envía los commits locales a un repositorio remoto configurado.

Flujo mínimo recomendado (resumido)

1. git init
2. git add .
3. git commit -m "Inicial: ..."
4. git remote add origin <url>
5. git push -u origin master
6. git checkout -b rama-heroes
7. trabajar, git add, git commit
8. git push -u origin rama-heroes
9. revisar PR en GitHub, mergear
10. git checkout master; git merge rama-heroes; git branch -d rama-heroes

En la práctica del taller se deben subir capturas de pantalla del historial y de los comandos ejecutados.
