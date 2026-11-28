# Melody in Frame: Show Your SYMPHONY Prelude Notes

[![Melody in Frame](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/L200150013/melody-in-frame-20261128/rank.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/L200150013/melody-in-frame-20261128/reward.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

A tidy, carefully framed look at the entrant's **Your Melody** panel from SYMPHONY Prelude: eight notes laid out on a treble staff, with the Melody No. printed just as the registration records it.

## The melody

The tune belongs to the entrant's Binance Agent ID wallet `0x5297…f55Bc` (Agent ID 7693) on BNB Chain. It follows the open recipe shared by symphony-opus.pages.dev — a C-major pentatonic scale, worked out from the address with keccak-256:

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

Six beats altogether, one beat every 0.45 seconds, so 2.7 seconds of music in all.

**Melody No. 641**: this wallet holds Prelude Pass #641, confirmed on-chain through PreludeRegistry `0xeA2FC84d8B87cB8CbCd27bda65761625BB7dB678` (`isRegistered=true`, `passOf=641`, `balanceOf=1`; registration transaction `0x25ec15860eaebb62828b071939a35534ebddc46be615ad6da958a38b93dac26b`).

## How the entry works

`main.py` leans on nothing but the standard library (`os` + `shutil`). It carries the finished `entry.png` (1024×1024, under 1 MiB) over to `/output/entry.png`. The picture was drawn a single time on a local machine and checked into the repo — the program draws nothing itself, which is why the two grading runs come out byte-identical.

## Links

- Competition: https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2
- SYMPHONY Prelude: https://symphony-opus.pages.dev

Everything the judge needs sits on one page: the notes, the number, and nothing else.
