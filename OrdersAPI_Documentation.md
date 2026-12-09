# API de gestión de pedidos con estructuras de datos avanzadas

**Autor:** Fran Sabater Estellés

**Curso académico:** 2026-2027

**Formación:** Máster en Desarrollo de Aplicaciones Web

**Repositorio:** [UE_M2_Task2](https://github.com/fjsabater-dev/UE_M2_Task2)

---

## Índice

1. [Introducción](#1-introducción)
2. [Enfoque de la tarea](#2-enfoque-de-la-tarea)
   - [2.1 Tecnologías](#21-tecnologías)
   - [2.2 FastAPI frente a Flask](#22-fastapi-frente-a-flask)
   - [2.3 Flujo de trabajo con Git](#23-flujo-de-trabajo-con-git)
   - [2.4 Plan de ramas](#24-plan-de-ramas)
   - [2.5 Arquitectura en capas](#25-arquitectura-en-capas)
   - [2.6 Mejoras aplicadas a partir de la tarea anterior](#26-mejoras-aplicadas-a-partir-de-la-tarea-anterior)
3. [Desarrollo rama a rama](#3-desarrollo-rama-a-rama)
   - [3.1 `feature/InitialEnv`](#31-featureinitialenv)
   - [3.2 `feature/ProjectStructure`](#32-featureprojectstructure)
   - [3.3 `feature/ProductsApi`](#33-featureproductsapi)
   - [3.4 `feature/OrdersApi`](#34-featureordersapi)
   - [3.5 `feature/BinarySearchTree`](#35-featurebinarysearchtree)
   - [3.6 `feature/LinkedList`](#36-featurelinkedlist)
   - [3.7 `feature/JsonPersistence`](#37-featurejsonpersistence)
   - [3.8 `feature/TestsDocs`](#38-featuretestsdocs)
   - [3.9 `feature/Documentation`](#39-featuredocumentation)
4. [Conclusiones y observaciones](#4-conclusiones-y-observaciones)
5. [Declaración de uso de IA](#5-declaración-de-uso-de-ia)
6. [Bibliografía](#6-bibliografía)

---

## 1. Introducción

Esta práctica consiste en desarrollar una API RESTful para gestionar los pedidos de una tienda en línea. Los pedidos están compuestos por varios productos, y la API permite crearlos, consultarlos, actualizarlos, eliminarlos y listarlos. El foco del ejercicio no está en la API en sí, sino en **cómo se guardan los datos**: en lugar de una base de datos, se usan estructuras de datos implementadas a mano.

**Objetivos:**

1. Almacenar los productos en un **árbol binario de búsqueda (BST)** para permitir búsquedas eficientes.
2. Almacenar los pedidos en una **lista enlazada**, donde cada nodo representa un pedido con varios productos.
3. Implementar la API con **FastAPI** o Flask.
4. Ofrecer endpoints para crear un producto, consultarlo por ID, y crear, consultar, actualizar, eliminar y listar pedidos.
5. Usar **JSON** para serializar y deserializar los datos de pedidos y productos.

**Endpoints de la API:**

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET    | `/health` | Comprobar que la API está activa |
| POST   | `/products` | Crear un producto |
| GET    | `/products/{product_id}` | Consultar un producto por ID |
| POST   | `/orders` | Crear un pedido |
| GET    | `/orders` | Listar todos los pedidos |
| GET    | `/orders/{order_id}` | Consultar un pedido por ID |
| PUT    | `/orders/{order_id}` | Actualizar un pedido (campos parciales) |
| DELETE | `/orders/{order_id}` | Eliminar un pedido |

## 2. Enfoque de la tarea

### 2.1 Tecnologías

| Tecnología | Uso | Motivo |
|------------|-----|--------|
| **Python 3.14** | Lenguaje | Lenguaje del módulo; las estructuras de datos se implementan en Python puro |
| **FastAPI** | Framework de la API | Validación automática con Pydantic, documentación interactiva y continuidad con la tarea anterior |
| **Uvicorn** | Servidor | Ejecuta la aplicación; se instala con `fastapi[standard]` y se lanza con `fastapi dev` |
| **Pydantic** | Validación de datos | Viene con FastAPI; valida tipos, rangos y reglas propias de los datos de entrada |
| **Módulo `json`** | Serialización | Librería estándar de Python para convertir las estructuras en ficheros JSON y viceversa |
| **pytest** | Tests automáticos | Recomendación del profesor en la tarea anterior; permite repetir todas las pruebas con un comando |
| **Bruno** | Pruebas manuales | Cliente HTTP cuya colección se guarda como ficheros de texto dentro del repositorio |
| **Git y GitHub** | Control de versiones | Ramas por funcionalidad integradas mediante pull requests |

### 2.2 FastAPI frente a Flask

En la tarea anterior dejé abierta la posibilidad de probar Flask en esta. Antes de empezar se compararon ambos frameworks para este ejercicio concreto:

| Aspecto | Flask | FastAPI |
|---|---|---|
| Validación de entrada | Manual, con `if` en cada endpoint | Automática con Pydantic; responde `422` si los datos no son válidos |
| JSON de entrada y salida | Explícito: `request.get_json()` y `jsonify()` | Implícito: lo hace el framework |
| Documentación | No viene de serie | `/docs` generada automáticamente |

Flask tenía un argumento a favor: el punto 5 del enunciado pide usar JSON para serializar, y en Flask esa conversión se ve en el código. Finalmente se eligió **FastAPI** por la validación automática, por la documentación interactiva y para poder reutilizar la estructura de la tarea anterior. El argumento de Flask se resolvió de otra forma: la serialización a ficheros se hace de forma explícita con el módulo `json` (rama `feature/JsonPersistence`), de modo que el punto 5 queda bien visible en el código.

### 2.3 Flujo de trabajo con Git

Se sigue el mismo flujo que en la tarea anterior, basado en Git Flow:

- **`main`**: versión entregable.
- **`develop`**: rama de integración.
- **`feature/<Nombre>`**: una rama por cada parte de la tarea, que sale de `develop` y vuelve a ella mediante **pull request** en GitHub.

Al terminar, `develop` se integra en `main` con un último pull request. Como novedad respecto a la tarea anterior, los mensajes de commit siguen la convención **Conventional Commits**, que indica con un prefijo el tipo de cambio:

| Prefijo | Uso |
|---------|-----|
| `chore:` | Entorno y configuración |
| `feat:` | Nueva funcionalidad |
| `test:` | Tests |
| `docs:` | README y documentación |

Cada rama se desarrolla entera y después se divide en commits pequeños, de una sola responsabilidad. Se ha procurado que **cada commit deje los tests pasando**, de forma que cualquier punto del historial sea funcional.

![Grafo de ramas del repositorio](docs/img/18-git-graph.png)

### 2.4 Plan de ramas

| # | Rama | Objetivo |
|---|------|----------|
| 1 | `feature/InitialEnv` | Entorno virtual y `requirements.txt` |
| 2 | `feature/ProjectStructure` | Aplicación mínima, routers `root` y `health` y configuración de pytest |
| 3 | `feature/ProductsApi` | Endpoints de productos con almacenamiento provisional |
| 4 | `feature/OrdersApi` | Endpoints de pedidos con almacenamiento provisional |
| 5 | `feature/BinarySearchTree` | Árbol binario de búsqueda para los productos |
| 6 | `feature/LinkedList` | Lista enlazada para los pedidos |
| 7 | `feature/JsonPersistence` | Serialización de productos y pedidos en ficheros JSON |
| 8 | `feature/TestsDocs` | Colección de Bruno e instrucciones de prueba |
| 9 | `feature/Documentation` | Este documento, capturas y versión final |

El orden es deliberado: **primero la API y después las estructuras de datos**. La API se apoya en un almacenamiento provisional (un diccionario y una lista de Python) que en las ramas 5 y 6 se sustituye por el árbol y la lista enlazada. Esto permitió avanzar sobre la parte que ya conocía de la tarea anterior y, sobre todo, comprobar que el diseño en capas funciona: al cambiar el almacenamiento, los endpoints no se modifican.

### 2.5 Arquitectura en capas

El código se organiza en capas, cada una con una única responsabilidad:

```
routers/     →  service/          →  structures/                 storage/
(HTTP:          (lógica de           (BST y lista enlazada:        (lectura y escritura
 rutas,          negocio:             dónde viven los datos         de los ficheros JSON)
 códigos)        validar, calcular)   en memoria)
```

- Los **routers** solo reciben la petición y devuelven la respuesta.
- Los **services** aplican las reglas de negocio (duplicados, totales, validación de productos) y son los únicos que conocen el almacenamiento.
- Las **estructuras** son Python puro: no saben nada de HTTP ni de productos, solo guardan un valor bajo una clave.
- El módulo de **storage** solo lee y escribe ficheros.

Estructura final del proyecto:

```
app/
├── main.py              # creación de la app, registro de routers y carga de datos
├── routers/             # endpoints (capa HTTP)
├── schemas/             # modelos Pydantic (validación de entrada)
├── service/             # lógica de negocio
├── storage/             # lectura y escritura de los ficheros JSON
└── structures/          # estructuras de datos (BST y lista enlazada)
bruno/                   # colección de Bruno
data/                    # ficheros JSON generados por la API (ignorados por git)
docs/img/                # capturas de este documento
tests/                   # tests automáticos (pytest)
```

### 2.6 Mejoras aplicadas a partir de la tarea anterior

La tarea anterior recibió varios comentarios del profesor. Todos se han tenido en cuenta en esta:

| Comentario | Cómo se ha resuelto |
|---|---|
| Incluir la declaración de uso de IA | Apartado [5](#5-declaración-de-uso-de-ia) de este documento |
| Limpiar `requirements.txt` (paquetes sin uso y duplicados) | Escrito a mano solo con las dependencias directas, con versiones fijadas y en UTF-8 ([3.1](#31-featureinitialenv)) |
| Códigos de error correctos (`503` en vez de `500`) | `500` cuando falla la escritura de datos, que es un error interno de la API ([3.7](#37-featurejsonpersistence)) |
| Evitar duplicados | `409` si se repite el ID de un producto y `422` si un pedido repite un producto ([3.3](#33-featureproductsapi), [3.4](#34-featureordersapi)) |
| Consultar en lote en vez de uno a uno | Los productos de un pedido se validan en una sola llamada, que informa de todos los que faltan a la vez ([3.4](#34-featureordersapi)) |
| Añadir tests automáticos | 52 tests con pytest: unitarios de las estructuras y del almacenamiento, y de API con `TestClient` |

Además, se ha **reutilizado el código de la tarea anterior** siempre que ha sido posible (`main.py`, `root.py`, `health.py`, la forma de los schemas y de los routers), cambiando solo lo necesario. Cada diferencia se explica en su rama.

## 3. Desarrollo rama a rama

Cada rama se explica con la misma estructura que en la tarea anterior: qué **decisión** llevó a crearla, qué se hizo y por qué (**justificación**) y cómo queda el proyecto al terminar (**conclusión**).

### 3.1 `feature/InitialEnv`

#### 3.1.1 Decisión

Como en la tarea anterior, la primera rama solo prepara el entorno: un entorno virtual `.venv` y un `requirements.txt`. La diferencia está en cómo se construye el `requirements.txt`, siguiendo el comentario del profesor.

#### 3.1.2 Justificación

En la tarea anterior el fichero se generó con `pip freeze > requirements.txt`. Eso tuvo dos problemas:

- **Paquetes sin uso.** `pip freeze` vuelca todo lo instalado, incluidas las dependencias de las dependencias, y el fichero acabó con unos 60 paquetes.
- **Codificación UTF-16.** En PowerShell 5.1, el operador `>` escribe en UTF-16, por lo que GitHub mostraba el fichero como binario y no se podía leer en la web.

Esta vez el fichero se escribe a mano, solo con las dependencias que usa el proyecto directamente:

```
fastapi[standard]==0.165.2
pytest==9.2.0
```

- `fastapi[standard]` instala FastAPI con su conjunto de dependencias recomendadas: Uvicorn, el comando `fastapi dev` y `httpx`, que necesita el cliente de pruebas de FastAPI.
- Las versiones se fijan con `==` para que cualquiera que clone el repositorio instale exactamente lo mismo.
- El resto de paquetes los resuelve `pip` al instalar.

En esta rama también se documenta en el README cómo crear el entorno e instalar las dependencias.

#### 3.1.3 Conclusión

El entorno es reproducible con dos dependencias legibles. El siguiente paso es la aplicación mínima.

### 3.2 `feature/ProjectStructure`

#### 3.2.1 Decisión

Se crea la aplicación mínima reutilizando la estructura de la tarea anterior. Como novedad, desde esta rama se configura **pytest**, para que cada rama posterior incluya sus propios tests.

#### 3.2.2 Justificación

**Código reutilizado.** `main.py`, `routers/root.py` y `routers/health.py` son prácticamente una copia de los de la tarea anterior. Solo cambian el nombre de la API y su descripción, y desaparece `load_dotenv()`: esta API no tiene base de datos ni credenciales, así que no necesita un fichero `.env`.

```python
from fastapi import FastAPI
from app.routers import health, root

# Create the FastAPI application and include the routers
app = FastAPI(
    # Swagger information
    title="Orders Management API",
    description="REST API for managing products and orders of an online store.",
  )

# Include the default router and the health router in the main app
app.include_router(root.router)
app.include_router(health.router)
```

**Configuración de pytest.** Se añade un fichero `pytest.ini`:

```ini
[pytest]
pythonpath = .
testpaths = tests
```

- `pythonpath = .` añade la raíz del proyecto a las rutas de importación. Sin esta línea, los tests no podían importar el paquete `app`.
- `testpaths = tests` indica dónde están los tests.

Los primeros tests comprueban `/` y `/health` con el `TestClient` de FastAPI, que simula peticiones HTTP sin necesidad de arrancar el servidor:

```python
def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

#### 3.2.3 Conclusión

La aplicación arranca, responde y tiene sus primeros tests automáticos. El siguiente paso es la API de productos.

### 3.3 `feature/ProductsApi`

#### 3.3.1 Decisión

Se crean los endpoints `POST /products` y `GET /products/{product_id}` con la estructura de capas de la tarea anterior (`schemas/`, `service/` y `routers/`). Los productos se guardan provisionalmente en un diccionario de Python, que se sustituirá por el árbol en la rama 5. Se toman tres decisiones de diseño:

- **El ID del producto lo envía el cliente**, como un código de producto o SKU, en lugar de generarlo la API.
- **Campos del producto:** `id`, `name`, `description` (opcional) y `price`. No se incluye `stock`.
- **Un ID repetido responde `409 Conflict`.**

#### 3.3.2 Justificación

**Por qué el ID lo envía el cliente.** Un BST busca en O(log n) solo si está equilibrado. Si la API generase IDs secuenciales (1, 2, 3…), cada producto nuevo sería mayor que todos los anteriores y se colocaría siempre a la derecha: el árbol degeneraría en una lista y las búsquedas pasarían a O(n). Con un ID enviado por el cliente, la forma del árbol depende del orden de alta de los productos, que es el caso de uso habitual de un BST. Además, los duplicados se detectan de forma natural: al insertar, si se llega a un nodo con la misma clave, el ID ya existe.

**Por qué sin `stock`.** Un campo de stock obligaría a descontar unidades al crear pedidos, devolverlas al borrarlos y recalcularlas al actualizarlos. Es lógica de negocio que el enunciado no pide y que desviaría el foco de las estructuras de datos.

**Schema.** Sigue el estilo de los schemas de la tarea anterior:

```python
class ProductCreate(BaseModel):
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: float = Field(..., gt=0)
```

Hay una diferencia respecto a la tarea anterior: el campo opcional se declara como `str | None` en lugar de `str`. Con `str`, el tipo no reflejaba que el valor puede ser nulo, y si el cliente enviaba `"description": null` explícitamente, Pydantic lo rechazaba con `422`.

**Service.** Contiene el almacenamiento y las reglas: `409` si el ID ya existe y `404` si no se encuentra. El almacenamiento es una variable "privada" del módulo (`_products`), de forma que solo el service puede tocarlo.

**Tests y aislamiento.** Como el almacenamiento es una variable de módulo, sobrevive entre tests: si un test crea el producto 10 y el siguiente también, el segundo recibiría un `409` inesperado. Para evitarlo se crea `tests/conftest.py` con una *fixture* de pytest que se ejecuta antes de cada test y sustituye el almacenamiento por uno vacío:

```python
@pytest.fixture(autouse=True)
def empty_products(monkeypatch):
    # Each test starts with an empty product storage
    monkeypatch.setattr(product_service, "_products", {})
```

Se añaden 7 tests que cubren los casos de éxito (`201`, `200`) y de error (`404`, `409`, `422`).

![POST /products devolviendo 201](docs/img/03-product-201.png)

![POST /products con un ID repetido devolviendo 409](docs/img/04-product-409.png)

![POST /products con datos inválidos devolviendo 422](docs/img/05-product-422.png)

![GET /products con un ID inexistente devolviendo 404](docs/img/06-product-404.png)

#### 3.3.3 Conclusión

La API ya crea y consulta productos, con validación y errores diferenciados, y los duplicados se rechazan con `409`. El siguiente paso son los pedidos.

### 3.4 `feature/OrdersApi`

#### 3.4.1 Decisión

Se crean los cinco endpoints de pedidos, con almacenamiento provisional en una lista de Python. Es la rama con más decisiones de diseño:

- **El ID del pedido lo genera la API** (1, 2, 3…) y nunca se reutiliza, aunque se borre un pedido.
- **El cliente envía** un nombre (`customer`) y una lista de líneas (`items`), cada una con `product_id` y `quantity`.
- **La respuesta incluye el pedido completo**: en cada línea se copian el nombre y el precio del producto, y se añade el `total`.
- **Todos los productos se validan en lote**, y si falta alguno se responde `422` con la lista completa de los que no existen.
- **Un pedido no puede repetir un producto** en dos líneas (`422`).
- **El `PUT` es parcial**, como en la tarea anterior, y devuelve el pedido actualizado.

#### 3.4.2 Justificación

**ID generado por la API.** Con los productos se eligió lo contrario por el árbol, pero aquí ese problema no existe: buscar en una lista enlazada es O(n) en cualquier caso, lleguen los IDs en el orden que lleguen. Además, un cliente no debería inventarse el número de su pedido. Igual que el `AUTO_INCREMENT` de MySQL de la tarea anterior, el contador nunca retrocede.

**Copia de nombre y precio.** Una tienda real guarda el precio que tenía el producto en el momento de la compra: si el precio cambia después, el pedido no debe cambiar. El `total` lo calcula siempre el servidor; si lo enviase el cliente, podría mandar el valor que quisiera. Se redondea a dos decimales para evitar los errores de precisión de los números `float`.

**Validación en lote.** Es la aplicación del comentario del profesor sobre consultar en lote. El service de productos ofrece una función que busca varios productos en una sola llamada:

```python
def find_products(product_ids: list[int]):
    return {product_id: _products.get(product_id) for product_id in product_ids}
```

El service de pedidos recoge todos los que faltan y responde una sola vez con la lista completa, en lugar de fallar en el primero:

```python
missing_ids = [product_id for product_id, product in products.items() if product is None]
if missing_ids:
    raise HTTPException(status_code=422, detail=f"Products not found: {missing_ids}")
```

Se usa `422` y no `404` porque el recurso de la URL (`/orders`) sí existe: lo que no es válido son los datos del cuerpo, que hacen referencia a productos inexistentes. Además, el service de pedidos nunca accede directamente al almacenamiento de productos, sino a través de esta función, por lo que el cambio al árbol no le afectará.

**Productos repetidos.** Es la parte de "evitar duplicados" aplicada a los pedidos. Como la regla depende de varios elementos de la lista a la vez, no se puede expresar con `Field`, y se usa un validador propio de Pydantic:

```python
@field_validator("items")
@classmethod
def validate_items(cls, items):
    return check_no_duplicated_products(items)
```

**`PUT` parcial y seguro.** Como en el `UserUpdate` de la tarea anterior, `customer` e `items` son opcionales y, si no llega ninguno, se responde `400`. Si llegan productos nuevos, se validan **antes** de modificar nada: así, una actualización que falla deja el pedido intacto, en lugar de cambiar el nombre y fallar después en los productos. A diferencia de la tarea anterior, el `PUT` devuelve el pedido completo y no solo un mensaje, porque al cambiar los productos cambia el total y el cliente necesita verlo.

Se añaden 16 tests, entre ellos uno que comprueba que un `PUT` fallido no modifica el pedido y otro que comprueba que los IDs no se reutilizan.

![POST /orders devolviendo el pedido con los productos copiados y el total](docs/img/07-order-201.png)

![POST /orders con productos inexistentes: 422 con todos los IDs que faltan](docs/img/08-order-422-missing.png)

![POST /orders con un producto repetido devolviendo 422](docs/img/09-order-422-duplicated.png)

![PUT /orders cambiando los productos: el total se recalcula](docs/img/11-order-put-200.png)

![PUT /orders sin campos devolviendo 400](docs/img/12-order-put-400.png)

![DELETE /orders devolviendo 200](docs/img/13-order-delete-200.png)

#### 3.4.3 Conclusión

La API cubre los siete endpoints del enunciado y aplica las reglas de negocio: productos validados en lote, sin duplicados, totales calculados por el servidor y actualizaciones que no dejan pedidos a medias. A partir de aquí, el trabajo se centra en sustituir el almacenamiento provisional por las estructuras de datos que pide el enunciado.

### 3.5 `feature/BinarySearchTree`

#### 3.5.1 Decisión

Se implementa un árbol binario de búsqueda y se usa para guardar los productos. Se toman cuatro decisiones:

- **Nueva carpeta `app/structures/`**, con estructuras genéricas (clave y valor) en Python puro.
- **Métodos iterativos en lugar de recursivos.**
- **Sin operación de borrado**, porque el enunciado no tiene ningún endpoint para eliminar productos.
- **Un método `height()`** para medir la altura del árbol y demostrar con tests cuándo está equilibrado y cuándo no.

#### 3.5.2 Justificación

**Funcionamiento.** Cada nodo guarda una clave (el ID del producto), un valor (los datos del producto) y dos hijos. Todo lo que queda a la izquierda de un nodo tiene una clave menor y todo lo que queda a la derecha, mayor. Para buscar, se compara con el nodo actual y se baja por un solo lado, descartando la mitad del árbol en cada paso:

```python
def search(self, key):
    current = self.root
    while current is not None: # Each step discards a whole subtree
        if key == current.key:
            return current.value
        current = current.left if key < current.key else current.right
    return None
```

`insert` recorre el mismo camino hasta encontrar un hueco y devuelve `False` si encuentra la misma clave, lo que el service convierte en un `409`.

**Por qué iterativo.** Los BST se suelen implementar con recursión, pero Python limita las llamadas recursivas anidadas a unas 1000. Si se dieran de alta 1000 productos con IDs consecutivos, el árbol degeneraría en una lista de 1000 niveles, una búsqueda recursiva provocaría un `RecursionError` y la API respondería con un `500`. Con bucles no existe ese límite. El recorrido en orden (`inorder`), que de forma recursiva ocupa tres líneas, se implementa con una pila explícita, que es lo que la recursión hace internamente.

**Degeneración del árbol, demostrada con tests.** Los mismos siete elementos dan árboles muy distintos según el orden de inserción:

```
Insertando 50, 30, 70, 20, 40, 60, 80:      Insertando 10, 20, 30, 40, 50, 60, 70:

            50                                10
          /    \                                \
        30      70                               20
       /  \    /  \                                \
     20   40  60   80                               ...  → 70

     altura 3                                     altura 7
```

```python
def test_height_of_balanced_tree():
    tree = build_tree([50, 30, 70, 20, 40, 60, 80])
    assert tree.height() == 3

def test_sequential_keys_degenerate_into_a_list():
    tree = build_tree([10, 20, 30, 40, 50, 60, 70])
    assert tree.height() == 7
```

Otro test inserta 5000 claves consecutivas para comprobar que la implementación iterativa no alcanza el límite de recursión.

**Sustitución del almacenamiento.** Para pasar del diccionario al árbol solo cambian `product_service.py` y la fixture de `conftest.py`:

```python
_products = BinarySearchTree() # key: product_id, value: product data

def create_product(product: dict):
    if not _products.insert(product["id"], product): # insert() returns False if the ID already exists
        raise HTTPException(status_code=409, detail="Product ID already exists")
    ...
```

Los routers, el service de pedidos y los 25 tests de API existentes no se modifican y siguen pasando. Es la prueba práctica de la arquitectura en capas:

![Pull request del BST: solo cambian el service y la fixture de los tests](docs/img/17-pr-bst-diff.png)

#### 3.5.3 Conclusión

Los productos se guardan en un BST implementado a mano, con 10 tests unitarios propios. El cambio de almacenamiento no ha afectado al resto de la aplicación. El siguiente paso es hacer lo mismo con los pedidos.

### 3.6 `feature/LinkedList`

#### 3.6.1 Decisión

Se implementa una lista enlazada y se usa para guardar los pedidos. Se toman tres decisiones:

- **Lista simple (solo puntero `next`) con puntero al último nodo (`tail`)**, en lugar de una lista doble.
- **La misma interfaz clave-valor que el BST**: `append`, `find`, `remove` y `to_list`.
- **Sin control de duplicados**, porque los IDs los genera la API y nunca se repiten.

#### 3.6.2 Justificación

**Funcionamiento.** Cada nodo guarda un pedido y una referencia al siguiente. La lista solo conoce el primer nodo (`head`) y el último (`tail`):

```
 head                                tail
  ↓                                   ↓
[ 1 | ●]──→ [ 2 | ●]──→ [ 3 | ●]──→ [ 4 | None]
```

- **Buscar** obliga a recorrer la lista desde el principio: O(n).
- **Añadir al final** es O(1) gracias a `tail`. Sin ese puntero, cada alta obligaría a recorrer toda la lista para encontrar el último nodo. Como los pedidos siempre se añaden al final, `tail` es la optimización más útil.
- La lista **conserva el orden de llegada**, por lo que `GET /orders` devuelve los pedidos en el orden en que se crearon.

Una lista doble (con puntero `prev`) permitiría recorrerla hacia atrás, pero ningún endpoint lo necesita y añadiría un puntero más que mantener en cada operación.

**El borrado, el método más delicado.** Como un nodo no sabe quién le apunta, `remove` recorre la lista con dos punteros (`previous` y `current`) para poder "saltar" el nodo borrado. Hay que contemplar varios casos: borrar el primero (se mueve `head`), uno intermedio, el último (se mueve `tail` hacia atrás) y el único (`head` y `tail` quedan vacíos):

```python
if current.key == key:
    if previous is None: # Removing the first node
        self.head = current.next
    else:
        previous.next = current.next # Skip the removed node
    if current is self.tail: # Removing the last node
        self.tail = previous
```

Si no se actualizase `tail` al borrar el último nodo, el siguiente `append` engancharía el pedido nuevo a un nodo que ya no está en la lista y se perdería. Hay un test específico para este caso.

**Actualización sin método `update`.** `find()` devuelve el mismo diccionario que guarda el nodo, no una copia. Como en Python las variables son referencias a objetos, cuando el service modifica el pedido está modificando directamente el que hay dentro de la lista.

**Sustitución del almacenamiento.** Igual que con el árbol, solo cambian `order_service.py` y la fixture de `conftest.py`; el bucle de búsqueda que había en el service pasa a estar dentro de la lista.

![GET /orders devolviendo los pedidos en orden de creación](docs/img/10-orders-list.png)

#### 3.6.3 Conclusión

Los pedidos se guardan en una lista enlazada implementada a mano, con 8 tests unitarios que cubren todos los casos de borrado. Las dos estructuras del enunciado están integradas. Falta que los datos sobrevivan a un reinicio de la API.

### 3.7 `feature/JsonPersistence`

#### 3.7.1 Decisión

Se serializan los productos y los pedidos en ficheros JSON con el módulo estándar `json`, para cumplir el punto 5 del enunciado y que los datos no se pierdan al reiniciar. Se toman estas decisiones:

- **Se guarda tras cada cambio** y **se carga al arrancar** la API.
- **Los productos se guardan en preorden**, no ordenados.
- **El fichero de pedidos guarda también el contador de IDs.**
- **Nuevo módulo `app/storage/json_storage.py`**, que solo lee y escribe ficheros.
- **Escritura segura** a través de un fichero temporal.
- **Errores con el código correcto:** `500` si falla la escritura y la API no arranca si un fichero está corrupto.
- **La carpeta `data/` se ignora en Git.**

#### 3.7.2 Justificación

**Cuándo guardar y cargar.** Guardar solo al apagar el servidor perdería todos los cambios si la API se cerrase de forma inesperada. Por eso cada operación que modifica datos reescribe su fichero. Para cargar los datos al arrancar se usa el `lifespan` de FastAPI: el código anterior al `yield` se ejecuta una vez, antes de atender peticiones.

```python
@asynccontextmanager
async def lifespan(app: FastAPI): # Code that runs when the API starts (before yield) and stops (after yield)
    product_service.load_products()
    order_service.load_orders()
    yield
```

En la tarea anterior no hacía falta, porque los datos vivían en MySQL. Aquí es la propia API la que tiene que reconstruir sus estructuras al arrancar.

**Primera trampa: el orden de los productos.** Lo natural sería guardar los productos con el recorrido en orden, que los devuelve ordenados por ID. Pero al cargarlos se volverían a insertar en orden creciente, y eso es precisamente lo que degenera el árbol: cada reinicio lo convertiría en una lista. La solución es guardarlos en **preorden** (primero el nodo, después su subárbol izquierdo y después el derecho). En preorden, cada nodo aparece antes que sus descendientes, así que al reinsertarlos el árbol se reconstruye con la misma forma exacta:

```
          50
         /  \          en orden → 30, 50, 70  (al cargar: árbol degenerado)
       30    70        preorden → 50, 30, 70  (al cargar: el mismo árbol)
```

**Segunda trampa: el contador de IDs.** Si al cargar se calculase el siguiente ID como "el mayor + 1", al borrar el último pedido y reiniciar se reutilizaría su ID. Por eso `orders.json` guarda también el contador:

```python
def _save_orders():
    json_storage.save(ORDERS_FILE, {"next_id": _next_id, "orders": _orders.to_list()})
```

En la captura se ve el resultado: los productos en el orden 50, 30, 70 (preorden) y el contador `next_id` en el fichero de pedidos.

![Ficheros data/orders.json y data/products.json](docs/img/14-data-json-files.png)

**Módulo de almacenamiento.** Es el equivalente al módulo de conexión con MySQL de la tarea anterior: allí estaba cómo conectar con la base de datos y aquí cómo leer y escribir los ficheros.

```python
def save(filename: str, data):
    path = DATA_DIR / filename
    temp_path = path.with_suffix(".tmp")
    try:
        DATA_DIR.mkdir(exist_ok=True)
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        os.replace(temp_path, path)
    except OSError:
        raise HTTPException(status_code=500, detail="Data could not be saved")
```

- **Escritura segura.** Se escribe en un fichero temporal y después se renombra sobre el definitivo con `os.replace`. Si el proceso se interrumpe a mitad de escritura, el fichero original queda intacto.
- **`500` si falla la escritura** (disco lleno, falta de permisos…). Es un error interno de la API, no de un servicio externo, por lo que corresponde un `500` y no un `503`, como señaló el profesor en la tarea anterior.
- **Fichero corrupto al arrancar.** La API no arranca y muestra el error. Si arrancase vacía, el siguiente guardado sobrescribiría el fichero y los datos se perderían sin avisar.
- **Ruta de la carpeta.** Se calcula a partir de la ubicación del propio módulo (`Path(__file__)`), de modo que los datos siempre van a `data/` en la raíz del proyecto, se arranque la API desde donde se arranque.
- **Legibilidad.** `indent=2` y `ensure_ascii=False` generan ficheros legibles, con tildes y eñes tal cual.

**`data/` fuera del repositorio.** Son datos que genera cada usuario al usar la API, no código. Si se versionaran, cada prueba ensuciaría el historial con cambios.

**Tests aislados del disco real.** Los tests crean productos y pedidos, y ahora eso escribiría en la carpeta `data/` de verdad. La fixture de `conftest.py` redirige la carpeta de datos a una carpeta temporal que pytest crea y borra en cada test (`tmp_path`). Se añaden 10 tests: unitarios del módulo de almacenamiento (incluido el `500` y el fichero corrupto), del preorden, y de persistencia, que simulan un reinicio vaciando las estructuras y volviendo a cargar los ficheros.

Para comprobarlo a mano, se reinició la API después de crear los datos: los pedidos seguían ahí y el nuevo pedido recibió el ID 3, sin reutilizar el ID del pedido borrado.

![Datos conservados tras reiniciar la API y nuevo pedido con ID 3](docs/img/15-persistence-restart.png)

#### 3.7.3 Conclusión

Los datos sobreviven a los reinicios: los productos se reconstruyen en el mismo árbol y los pedidos en el mismo orden, sin reutilizar IDs. Con esta rama la API cumple los cinco objetivos del enunciado y tiene 52 tests automáticos.

![Ejecución de los 52 tests con pytest](docs/img/01-pytest-results.png)

### 3.8 `feature/TestsDocs`

#### 3.8.1 Decisión

Como en la tarea anterior, esta rama guarda la colección de Bruno en el repositorio y documenta cómo probar la API. Respecto a la tarea anterior hay dos cambios:

- **Las URLs usan la variable `{{baseUrl}}` del entorno `local`.** En la tarea anterior el documento lo indicaba así, pero cada petición tenía la URL escrita a mano. Esta vez se ha hecho como se describía.
- **Una petición por endpoint**, agrupadas en las carpetas `Health`, `Products` y `Orders`. Los casos de error se prueban editando el cuerpo o la URL antes de enviar.

#### 3.8.2 Justificación

**Reparto entre pytest y Bruno.** Al principio se planteó una petición de Bruno por cada caso de prueba, con aserciones para ejecutarlas todas de golpe. Se descartó porque eso es justo lo que ya hacen los 52 tests de pytest, que se ejecutan con un solo comando, y habría llenado el repositorio de ficheros redundantes. Así, cada herramienta tiene su papel:

- **pytest** comprueba automáticamente todos los casos, de éxito y de error.
- **Bruno** sirve para explorar la API manualmente y obtener las capturas de este documento.

**Colección versionada y sin secretos.** Bruno guarda cada petición como un fichero de texto, de modo que la colección se versiona con el código. Solo contiene la URL local de la API.

**Cómo usarla:**

1. Borrar la carpeta `data/` para empezar sin datos y arrancar la API con `fastapi dev app/main.py`.
2. Abrir `bruno/OrdersAPI` en Bruno y seleccionar el entorno `local`.
3. Ejecutar las peticiones en orden: primero los productos, porque los pedidos los necesitan.

Las capturas de las ramas anteriores se obtuvieron con esta colección. Los datos de prueba se eligieron con IDs desordenados (50, 30, 70) para que el árbol quedase equilibrado.

![Colección de Bruno](docs/img/16-bruno-collection.png)

![Swagger UI con todos los endpoints](docs/img/02-swagger-final.png)

#### 3.8.3 Conclusión

La API se puede probar de forma automática con pytest y de forma manual con Bruno, y ambas pruebas son reproducibles desde el repositorio.

### 3.9 `feature/Documentation`

#### 3.9.1 Decisión

Esta rama no modifica la funcionalidad de la API. Añade este documento y sus capturas, y cierra el proyecto:

- **Documento en español en la raíz** (`OrdersAPI_Documentation.md`), con las capturas en `docs/img/`, igual que en la tarea anterior. El README, en inglés, enlaza a él.
- **Versión `1.0.0`.** Durante el desarrollo, la API mostraba la versión `0.0.0`. Al terminar se sube a `1.0.0` en el endpoint raíz y también en la configuración de FastAPI, que hasta ahora mostraba en Swagger su valor por defecto (`0.1.0`).
- **README final**, sin el aviso de "trabajo en curso" que ha tenido durante el desarrollo.

#### 3.9.2 Justificación

El README es la puerta de entrada: explica qué es el proyecto, cómo instalarlo, cómo probarlo y qué endpoints tiene. Este documento explica cómo se ha construido: las decisiones de cada rama, el código y las conclusiones. Las capturas se guardan en el repositorio con rutas relativas, para que el documento y sus imágenes viajen juntos.

#### 3.9.3 Conclusión

El repositorio contiene el código, los tests, la colección de pruebas y la documentación. El último paso es el pull request de `develop` a `main`, que deja la versión 1.0.0 en la rama principal.

---

## 4. Conclusiones y observaciones

### Resultado

Se ha construido una API REST con FastAPI que cumple los cinco objetivos del enunciado: guarda los productos en un árbol binario de búsqueda y los pedidos en una lista enlazada, ambos implementados a mano; ofrece los siete endpoints pedidos; y serializa los datos en JSON para que sobrevivan a los reinicios. Además, aplica todos los comentarios del profesor sobre la tarea anterior y está cubierta por 52 tests automáticos.

### Dificultades y aprendizajes

- **Elegir quién genera los IDs depende de la estructura de datos.** La misma pregunta tiene respuestas distintas: en los productos, IDs secuenciales degenerarían el árbol; en los pedidos, a la lista le da igual el orden.
- **El límite de recursión de Python.** Un BST degenerado puede superar las 1000 llamadas recursivas; por eso los métodos son iterativos.
- **Serializar un árbol no es trivial.** Guardarlo ordenado parece lo lógico, pero destruye su forma al cargarlo; el preorden la conserva.
- **Los casos límite de la lista enlazada.** El borrado del último nodo obliga a actualizar `tail`, un error fácil de cometer y difícil de ver sin un test específico.
- **Aislar los tests.** El almacenamiento en variables de módulo y la escritura en disco hacían que los tests dependieran unos de otros y de los ficheros reales; las fixtures de pytest (`monkeypatch` y `tmp_path`) lo resuelven.
- **La arquitectura en capas se nota al cambiar algo.** Sustituir el almacenamiento provisional por el árbol y la lista solo tocó un fichero de código en cada caso.

### Observaciones

- **Degeneración del BST.** El árbol no se reequilibra solo. Si los productos se dan de alta con IDs crecientes, las búsquedas pasan a O(n). Un árbol autoequilibrado (AVL o rojo-negro) mantendría siempre O(log n).
- **Búsqueda lineal en los pedidos.** Consultar, actualizar o borrar un pedido recorre la lista: O(n). Es lo que pide el enunciado, pero con muchos pedidos sería lento; un diccionario o un árbol indexado por ID lo resolvería.
- **Reescritura completa de los ficheros.** Cada cambio reescribe el fichero entero (O(n)). Con pocos datos no importa, pero una base de datos solo escribe lo que cambia.
- **Sin vuelta atrás si falla el guardado.** Si la escritura falla, la API responde `500`, pero el cambio ya está en memoria y se perdería al reiniciar. Resolverlo requeriría deshacer el cambio, que es lo que ofrecen las transacciones de una base de datos.
- **Un solo proceso.** Los datos viven en memoria del proceso. Si se ejecutaran varias instancias de la API, cada una tendría sus propias estructuras y se sobrescribirían los ficheros entre sí.
- **`float` para el dinero.** Los precios y totales se redondean a dos decimales para evitar errores de precisión; en una aplicación real de pagos se usaría `Decimal`.
- **`PUT` parcial.** En REST estricto, actualizar solo algunos campos corresponde a `PATCH`; se mantiene `PUT` por coherencia con la tarea anterior.
- **Servicios acoplados a FastAPI.** Los services lanzan `HTTPException`, como en la tarea anterior. Es sencillo, pero impide reutilizarlos fuera de FastAPI sin cambios.

Mejoras futuras a considerar:

- Reconstruir el árbol **equilibrado** al cargar los datos, insertando primero la mediana y después las medianas de cada mitad.
- Añadir el **borrado de productos** en el BST (con sus tres casos: nodo sin hijos, con un hijo y con dos hijos).
- Un campo de **stock** en los productos, descontado al crear pedidos.
- Probar **Flask**, que sigue pendiente desde la tarea anterior.

## 5. Declaración de uso de IA

En esta práctica se ha utilizado **Claude** (Anthropic), a través de Claude Code, como asistente de aprendizaje. He orquestado el desarrollo y tomado las decisiones de diseño; la IA guiaba cada paso y proponía el código, que yo escribía, probaba y subía al repositorio. También revisó mi trabajo antes de cada commit y redactó un primer borrador de este documento, que he revisado.

Con su apoyo he aprendido, entre otras cosas:

- Las **fixtures de pytest** (`conftest.py`, `monkeypatch`, `tmp_path`) para aislar los tests.
- Los recorridos **iterativos** del árbol y su **serialización en preorden**.
- El **`lifespan` de FastAPI** y la **escritura segura** de ficheros.
- Los **validadores propios de Pydantic** (`field_validator`).

## 6. Bibliografía

Documentación oficial consultada durante el desarrollo (consultada en diciembre de 2026):

1. FastAPI. *FastAPI documentation*. <https://fastapi.tiangolo.com/>
2. FastAPI. *Lifespan Events*. <https://fastapi.tiangolo.com/advanced/events/>
3. Pydantic. *Pydantic documentation: Validators*. <https://docs.pydantic.dev/latest/concepts/validators/>
4. pytest. *pytest documentation: How to use fixtures*. <https://docs.pytest.org/en/stable/how-to/fixtures.html>
5. Python. *json — JSON encoder and decoder*. <https://docs.python.org/3/library/json.html>
6. Python. *pathlib — Object-oriented filesystem paths*. <https://docs.python.org/3/library/pathlib.html>
7. Python. *os.replace*. <https://docs.python.org/3/library/os.html#os.replace>
8. Python. *sys.getrecursionlimit*. <https://docs.python.org/3/library/sys.html#sys.getrecursionlimit>
9. Bruno. *Bruno documentation*. <https://docs.usebruno.com/>
10. Conventional Commits. *Conventional Commits 1.0.0*. <https://www.conventionalcommits.org/en/v1.0.0/>
11. Mozilla. *HTTP response status codes*. <https://developer.mozilla.org/en-US/docs/Web/HTTP/Status>
