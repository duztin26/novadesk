"""Pone nombre, servidor y llave de NovaDesk en el submodulo hbb_common (solo valores publicos)."""
import pathlib

CONFIG = pathlib.Path("libs/hbb_common/src/config.rs")
CHANGES = {
    'RwLock::new("RustDesk".to_owned())': 'RwLock::new("NovaDesk".to_owned())',
    'RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"]': 'RENDEZVOUS_SERVERS: &[&str] = &["remoto.novafix.info"]',
    'RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw="': 'RS_PUB_KEY: &str = "39GDUVM78omFV2G2cWeqskfKfaJnRtvu2adxvKyPE9o="',
}

text = CONFIG.read_text(encoding="utf-8")
for old, new in CHANGES.items():
    # Si RustDesk cambia estas lineas, la compilacion debe fallar y no salir sin marca.
    assert text.count(old) == 1, f"no encontrado: {old}"
    text = text.replace(old, new)
CONFIG.write_text(text, encoding="utf-8")
print("marca aplicada")
