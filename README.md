# Melody in Frame: Show Your SYMPHONY Prelude Notes

[![Melody in Frame](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/L200150013/melody-in-frame-20261128/rank.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/L200150013/melody-in-frame-20261128/reward.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

A clean, carefully framed presentation of the entrant's **Your Melody** section
for SYMPHONY Prelude — eight notes on a treble staff, with the Melody No.
shown exactly as registered.

## The melody

Derived from the entrant's Binance Agent ID wallet
`0x5297…f55Bc` (Agent ID 7693) on BNB Chain, using the public derivation
published by symphony-opus.pages.dev (C-major pentatonic scale, keccak-256 of
the address):

| # | Note | Beats |
|---|------|-------|
| 1 | D5 | 1 |
| 2 | G4 | 1 |
| 3 | G5 | 1 |
| 4 | A5 | ½ |
| 5 | E5 | ½ |
| 6 | E5 | 1 |
| 7 | C4 | ½ |
| 8 | C5 | ½ |

6 beats at 1 beat = 0.45 s, 2.7 s total.

**Melody No. 641**: the wallet is registered for Prelude — Prelude Pass #641, verified on-chain against PreludeRegistry `0xeA2FC84d8B87cB8CbCd27bda65761625BB7dB678` (`isRegistered=true`, `passOf=641`, `balanceOf=1`; registration tx `0x25ec15860eaebb62828b071939a35534ebddc46be615ad6da958a38b93dac26b`).

## How the entry works

`main.py` is standard library only (`os` + `shutil`). It copies the
pre-rendered `entry.png` (1024×1024, under 1 MiB) to `/output/entry.png`.
The image is rendered once, locally, and committed — the program itself does
no rendering, so the two grading runs produce byte-identical output.
v2 replaces the v1 dash with the registered Melody No. 641; the eight notes are unchanged.

## Links

- Competition: https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2
- SYMPHONY Prelude: https://symphony-opus.pages.dev
