# Registro del Uso de IA - Evaluación Sumativa 4

**Asignatura:** Programación Back End
**Estudiante:** Jean La Torre

---


 ## Bitácora de uso de IA - API REST de productos

 Este registro resume el trabajo solicitado para las etapas 0 a 4. Las pruebas automatizadas indicadas se ejecutaron contra la base de pruebas de Django; no equivalen a una ejecución manual en Thunder Client.

 ### Etapa 0: Configuración de Django REST Framework

 - **Prompts clave:** “Revisa el modelo principal de mi ferretería y dime si tiene los campos nombre, categoria, precio y stock” y “Crea un Serializer en Django REST Framework para mi modelo Producto y las vistas/rutas para GET /api/productos/ y el detalle, respondiendo en JSON”.
 - **Respuesta de la IA:** Detectó que DRF no estaba instalado y añadió la dependencia, registró `rest_framework`, creó `ProductoSerializer` y preparó las vistas y rutas iniciales de la API.
 - **Validé o ajusté manualmente:** Revisé el modelo `Producto` y confirmé que ya contenía `nombre`, `categoria`, `precio` y `stock`. La base local tenía 42 productos y el fixture disponible contenía 40, por lo que no era necesario volver a poblarla. Después comprobé la instalación y ejecuté `python manage.py check`.

 ### Etapa 1: Lectura pública con GET

 - **Prompt clave (foco de la solicitud anterior):** “GET /api/productos/ (listado, 200) y GET /api/productos// (detalle, 200 o 404) respondiendo en JSON”.
 - **Respuesta de la IA:** Implementó `GET /api/productos/` y `GET /api/productos/<id>/` con vistas genéricas de DRF. Las lecturas quedaron públicas.
 - **Validé o ajusté manualmente:** Revisé las rutas en `catalogo/api_urls.py` y confirmé que el detalle requiere un ID en la URL. Ejecuté las pruebas de listado, detalle y no encontrado: las tres respondieron con los códigos y el tipo JSON esperados.

 ### Etapa 2: CRUD y validaciones

 - **Prompt clave:** “Agrega las operaciones POST, PUT/PATCH y DELETE, y validaciones en el serializer para rechazar datos inválidos con código 400, como precio o stock negativos o campos vacíos”.
 - **Respuesta de la IA:** Amplió las vistas para crear, actualizar y eliminar. El serializer rechaza valores negativos en `precio` y `stock`, y los campos requeridos vacíos.
 - **Validé o ajusté manualmente:** Confirmé que `PATCH` permite omitir campos no modificados y que las operaciones usan la misma validación. Ejecuté pruebas de creación, actualización, eliminación y entradas inválidas; los casos inválidos devolvieron `400`.

 ### Etapa 3: JWT, rotación, blacklist y permisos por método

 - **Prompt clave:** “Configura djangorestframework-simplejwt en mi proyecto con las rutas POST /api/token/ y POST /api/token/refresh/. Haz que los métodos GET sigan siendo públicos y que POST, PUT, PATCH y DELETE exijan JWT válido (devolviendo 401 sin token). Dame también recomendaciones de seguridad concretas”.
 - **Respuesta de la IA:** Configuró SimpleJWT con access de 5 minutos, refresh de 1 día, rotación y blacklist. Añadió una regla que permite métodos seguros sin autenticación y exige usuario autenticado para escritura.
 - **Validé o ajusté manualmente:** Revisé que `SAFE_METHODS` deja GET público y que las rutas token usan SimpleJWT. Se aplicaron las migraciones de blacklist. Las pruebas verificaron emisión/rotación de tokens, rechazo del refresh reutilizado, `401` para escrituras sin token y acceso público de GET. También se ejecutaron `python manage.py check` y `python manage.py migrate --check`.
 - **Decisión técnica pendiente de considerar:** El permiso implementado acepta cualquier usuario con JWT válido para escribir; si solo personal autorizado debe modificar el catálogo, habrá que añadir una regla de rol, por ejemplo `is_staff`.

 ### Etapa 4: Colección Thunder Client y registro de pruebas

 - **Prompt clave:** “Genera una colección exportable en formato JSON compatible con Thunder Client” para probar token, refresh, GET, CRUD y los códigos esperados, guardada como `thunder_collection_productos.json`.
 - **Respuesta de la IA:** Generó la colección con 14 requests, incluyendo llamadas autenticadas y casos de escritura sin token. También creó una guía de `curl.exe` para PowerShell.
 - **Validé o ajusté manualmente:** Comprobé que el archivo es JSON válido y que contiene 14 requests con IDs únicos. La colección usa variables `username`, `password`, `accessToken`, `refreshToken`, `productoId` y `productoCreadoId`; hay que configurarlas en el entorno activo de Thunder Client y actualizar los dos tokens después de cada refresh rotado.
 - **Registro de pruebas:** Se creó [pruebas_api.md](./pruebas_api.md) con la matriz de casos, los códigos esperados y una lista de verificación para importar y ejecutar la colección.
 - **Estado manual:** La importación y ejecución desde la interfaz de Thunder Client siguen pendientes. La guía de PowerShell usa `curl.exe` explícitamente y `ConvertTo-Json -Compress` para reducir problemas con el alias y el escapado de comillas; no se registró aquí una ejecución real que haya fallado por comillas. Las pruebas automatizadas usan una base aislada. Para la ejecución manual, eliminar el producto creado al finalizar y confirmar que su detalle devuelve `404`.

 ## Reflexión personal
