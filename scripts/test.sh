#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/env.sh"
cd "$RP2350_ROOT"
mkdir -p build/tests
cc -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined -I02-la-pico2/protocol tests/test_protocol.c -o build/tests/test_protocol
build/tests/test_protocol
cc -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined -I02-la-pico2/protocol tests/test_trigger.c -o build/tests/test_trigger
build/tests/test_trigger
cc -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined -I02-la-pico2/firmware -I02-la-pico2/protocol 02-la-pico2/firmware/decoders.c tests/test_decode.c -o build/tests/test_decode
build/tests/test_decode
cc -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined -I02-la-pico2/firmware -I02-la-pico2/protocol 02-la-pico2/firmware/autodetect.c 02-la-pico2/firmware/decoders.c tests/test_autodetect.c -o build/tests/test_autodetect
build/tests/test_autodetect
cc -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined -I02-la-pico2/firmware -I02-la-pico2/protocol 02-la-pico2/firmware/font6x8.c tests/test_ui.c -o build/tests/test_ui
build/tests/test_ui
cc -std=c11 -Wall -Wextra -Werror -fsanitize=address,undefined -I02-la-pico2/firmware tests/test_capture_buffer.c -o build/tests/test_capture_buffer
build/tests/test_capture_buffer
python3 tests/test_host_la.py
python3 tests/test_stream.py
python3 tests/test_demo.py
python3 tests/test_esp32_link_unit.py
# Compile the real UI against panel/button stubs: verify time rulers, square
# edges, pan/zoom bounds, independent pages, AUTO and redraw batching.
mkdir -p build/tests
cc -std=c11 -Wall -Wextra -Wno-unused-function -I02-la-pico2/firmware -I02-la-pico2/protocol \
   tools/render_ui.c 02-la-pico2/firmware/ui.c 02-la-pico2/firmware/font6x8.c 02-la-pico2/firmware/decoders.c \
   02-la-pico2/firmware/autodetect.c -o build/tests/render_ui
build/tests/render_ui --selftest
# The sigrok driver tests need the host stack built with scripts/build.sh host.
if [[ -x "$RP2350_ROOT/.local/bin/sigrok-cli" ]]; then
    python3 tests/test_integration.py
else
    echo 'sigrok-cli not built, skipping the driver integration tests' >&2
fi
