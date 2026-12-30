"""Pone nombre, servidor y llave de NovaDesk en el submodulo hbb_common (solo valores publicos)."""
import os
import pathlib

CONFIG = pathlib.Path("libs/hbb_common/src/config.rs")
CHANGES = {
    'RwLock::new("RustDesk".to_owned())': 'RwLock::new("NovaDesk".to_owned())',
    'RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"]': 'RENDEZVOUS_SERVERS: &[&str] = &["remoto.novafix.info"]',
    'RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw="': 'RS_PUB_KEY: &str = "39GDUVM78omFV2G2cWeqskfKfaJnRtvu2adxvKyPE9o="',
}

def patch(path, changes):
    text = path.read_text(encoding="utf-8")
    for old, new in changes.items():
        # Si RustDesk cambia estas lineas, la compilacion debe fallar y no salir sin marca.
        assert text.count(old) == 1, f"no encontrado: {old}"
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")


patch(CONFIG, CHANGES)
# Sin esto, cuentas y sincronizacion irian por defecto a los servidores de RustDesk.
patch(pathlib.Path("src/common.rs"), {'"https://admin.rustdesk.com".to_owned()\n}': '"https://remoto.novafix.info".to_owned()\n}'})
patch(pathlib.Path("src/platform/windows.rs"), {'"RustDesk Output"': '"NovaDesk"'})
# Version de clientes (tipo QuickSupport): solo recibe conexiones y se aceptan con un clic.
if os.environ.get("NOVADESK_VARIANT") == "cliente":
    DECL = "pub static ref {}: RwLock<HashMap<String, String>> = "
    patch(CONFIG, {
        DECL.format(name) + "Default::default();":
        DECL.format(name) + f'RwLock::new(HashMap::from([("{key}".to_owned(), "{value}".to_owned())]));'
        for name, key, value in (("HARD_SETTINGS", "conn-type", "incoming"),
                                 ("OVERWRITE_SETTINGS", "approve-mode", "click"))
    })
print("marca aplicada")
