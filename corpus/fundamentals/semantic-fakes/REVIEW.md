# Verification and architectural review

This candidate corpus targets Okkama 0.9 development, where ordinary code can construct a role fake. It does not advance the canonical gate or approve the proposed text.

Pinned source for replay: [Okkama develop at `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [the ordinary-mode fake change](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Use Okkama and Sparrow built with `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli` from that revision's Rust workspace, with the `std` tree from the same revision (Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`).

Results and the reviewed corpus revision will be recorded here after replay and independent review.
