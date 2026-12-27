#!/usr/bin/env python3
"""Add a size/alignment check to Pumpkin's name-based payload downcasts."""
import sys

ROOT = sys.argv[1]
PATH = f"{ROOT}/crates/pumpkin-core/src/plugin/api/events/mod.rs"

HELPER = '''/// Returns true only when the erased payload has the same in-memory shape as `T`.
///
/// The downcasts below are name based, because `TypeId` is not stable across the
/// dynamic-library boundary between the server binary and a native plugin. A matching
/// name does not prove the layouts match: when host and plugin were built from
/// slightly different sources, reinterpreting the pointer makes every field read
/// garbage. Comparing size and alignment first turns that memory corruption into a
/// skipped handler.
fn payload_shape_matches<T: Payload + 'static>(payload: &(dyn Payload + '_)) -> bool {
    core::mem::size_of_val(payload) == core::mem::size_of::<T>()
        && core::mem::align_of_val(payload) == core::mem::align_of::<T>()
}

'''

src = open(PATH).read()
if "payload_shape_matches" in src:
    print("guard already present")
    sys.exit(0)

anchor = "impl dyn Payload + '_ {"
assert anchor in src, "anchor not found"
src = src.replace(anchor, HELPER + anchor, 1)

pairs = [
    ("pub fn downcast_arc<T: Payload + 'static>(payload: Arc<dyn Payload>) -> Option<Arc<T>> {",
     "T::get_name_static() && payload_shape_matches::<T>(&*payload)"),
    ("pub fn downcast_mut<T: Payload + 'static>(&mut self) -> Option<&mut T> {",
     "T::get_name_static() && payload_shape_matches::<T>(self)"),
    ("pub fn downcast_ref<T: Payload + 'static>(&self) -> Option<&T> {",
     "T::get_name_static() && payload_shape_matches::<T>(self)"),
]
for sig, cond in pairs:
    i = src.index(sig)
    j = src.index("if ", i)
    k = src.index("T::get_name_static() {", j)
    src = src[:k] + cond + " {" + src[k + len("T::get_name_static() {"):]

open(PATH, "w").write(src)
print("guard applied to", PATH)
