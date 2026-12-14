# Hosts de respaldo (backupHosts)

Utilice sólo una imagen de espejo del mismo sitio que corresponde a la sintaxis de la ruta, el ID de trabajo, el ID de capítulo y la interfaz. Un sitio web separado con la misma plantilla pero diferentes datos todavía deben utilizar diferentes reglas.

```json
{
  "host": "https://www.example.com",
  "backupHosts": ["https://mirror.example.net", "https://mirror.example.org"]
}
```

`backupHosts` se puede omitir, hasta 8. Llenar en una fuente completa de HTTP (S), excluyendo caminos, parámetros, clips, códigos de cuenta; los nombres de dominio repetidos se pesarán y se eliminarán. La estación principal HTTPS no permite HTTP nombres de dominio de copia de seguridad. La página de edición se puede rellenar con un nombre de dominio para cada línea y se exporta un grupo.

## AutoSelection

- Cuando la solicitud para dentro de la estación de lanzamiento es lanzada por primera vez, la estación principal y el nombre de dominio de copia de seguridad se emiten con una detección ligera y sin soporte de GET . Utilice el párrafo de respuesta solamente, sin enviar una búsqueda, registro u otra forma de negocio, y sin guardar la detección Cookie. La primera persona para volver a la respuesta normal se selecciona, y el estado de error, página de espacio de validación identificada no es una respuesta normal.
- La misma regla también solicita compartir una dirección. La sesión actual utiliza un caché de diapositivas de 10 minutos y sigue solicitando una extensión; no se repite para cada imagen hasta que esté ocioso durante mucho tiempo, si el caché falla, o si se vuelve a comprobar por su propia iniciativa. Re-seleccione después de volver a la aplicación y establecer la reserva manualmente.
- Sólo conexiones/timeout/ TLS malfunctions y 408, 502, 503, 504 pueden desencadenar una reelección y una re-prueba para el cuerpo no solicitado GET / HEAD . 401, 403, 404, 429, error de inicio de sesión/validación, y la resolución de espacios en blanco no activará una re-prueba.
- Público JSON/ Formulario POST Una consulta también se puede enviar una vez al dominio seleccionado, pero no se reproducirá automáticamente como resultado del fracaso. Contiene el número de cuenta, contraseña, frases Token, un solicitante no transparente y otros efectos secundarios. La dirección original se mantiene por defecto y está claramente autorizada en toda la fuente; se fija manualmente y no eludi el límite de autenticación. `auth` Se especifica la dirección de la declaración.
- La primera página de la detección no es una validación de la página de negocio: si la primera página ha fallado (por ejemplo, el acceso requiere códigos de registro o autenticación), la dirección original se mantiene para probar la solicitud de negocio; el usuario también puede fijar manualmente el nombre de dominio conocido. La detección mide sólo la respuesta actual y no garantiza una tasa de absorción posterior o la consistencia del contenido.

## Dirección y certificado

Sólo se pide que se reescriba la fuente en la lista principal de la estación/back-up, con el camino real, el código, los parámetros y los clips retenidos; el enlace relativo sigue siendo analizado desde la corriente baseUrl y la capa de transferencia se retira a la fuente seleccionada. CDN, exterior API no reescribir. Las imágenes de la estación y los recursos actuales permanecen en la misma dirección; terceros directamente accedidos dentro de la página original o recurso URL no amplíe esta lista.

Los interruptores antes de que se inyecte la autenticación. Cookie, Autoration, Host y el encabezado de autenticación declarado no se envían de la fuente original; el encabezado de autenticación es reevaluado según el objetivo actual `auth.inject.origins` y pathPrefix , y Cookie se mantiene de acuerdo con la fuente respectiva. El nombre de dominio de copia de seguridad no entra automáticamente en el rango de confianza del autor.

## Selección manual

En los menús “Más” gestionados por las reglas, las reglas con un nombre de dominio de copia de seguridad aparecerán como “selección de cable”. Apoyar la estación principal automática, fija o el nombre de dominio de back-up fijo mostrará las líneas y direcciones de uso actuales, y se puede volver a probar en modo automático. Se fija y luego no salta automáticamente. Las reglas protegidas continúan ocultando nombres de dominio y mostrando sólo números de línea fija: línea 1 (línea principal), línea 2 ... .

Los ajustes manuales se guardan por reglas y configuración de dominio maestro, y la regla JSON no se escribe de nuevo. La selección fija antigua no se sigue cuando se cambia el nombre de dominio principal.

## Política predeterminada para las reglas de autenticación

`auth` (incluyendo las reglas compatibles de inicio de sesión URL ) se configuran para utilizar la estación principal por defecto, sin detectar o cambiar automáticamente la línea de back-up. Los usuarios todavía pueden establecer la línea manualmente en "selección de línea" ; el certificado de autenticación debe cumplir los orígenes del objetivo / pathPrefix límite, y Cookie no copiará a través del dominio.

Configurar sólo cuando el usuario ha confirmado el sistema de autenticación compartido espejo `auth.allowHostSwitch: true` Y... `auth.inject[].origins` o WebView Entrada de inicio de sesión. `origins` Indica claramente las fuentes alternativas permitidas. Dos no son necesarias. `allowHostSwitch` es un valor booleano opcional, por defecto falso, no extiende la confianza de los orgins; la solicitud de autenticación automatizada todavía está pendiente pathPrefix Límite.
