![Auren, an experimental programming language](assets/auren.svg)

# Auren · Language showcase

I’m building Auren, a programming language with an interpreter written in Python. This walkthrough covers three behaviors I test when I change the language. The interpreter and its development history are private.

[Sample program](examples/retry.aur) · [Receipt checks](evidence/test_receipts.py) · [Parser limits](evidence/boundaries.md) · [JSON diagnostic](evidence/diagnostic.json)

## Try the reservation challenge

**One seat is left.** Customer 0 books it, loses the confirmation and retries. Customer 1 then tries to book it. Each customer uses the same request ID on every attempt.

The program prints `true`, `true`, `false`, then `0` seats left. **Does that prove the right customer owns the seat?** Pick an answer to reveal the explanation.

<details>
<summary>Yes, the first request succeeded and the last one failed.</summary>

The responses look right. But imagine a bug that always gives the receipt to customer 1. Every printed value could still match. Check who holds the receipt to catch the bug.

</details>

<details>
<summary>No, I also need to check the receipt.</summary>

Exactly. Customer 0 should hold the only receipt. The expected flags in ID order are <code>[true, false]</code>. Reverse the customers and the flags switch, even though the printed values stay the same.

</details>

This is a walkthrough with fixed examples. [Run the Python checks](#run-the-python-checks) to test the receipt rule locally.

## How the retry works

A customer reserves the last item. The confirmation gets lost, so the app retries the request. A second customer then tries to reserve the same item.

In [retry.aur](examples/retry.aur), the order of these two checks decides whether the first customer gets the original answer.

```text
if accepted[id]
    return true
end
if stock == 0
    return false
end
```

![Recorded output from the development checkout. The retry succeeds, the second request fails and stock ends at zero.](assets/retry.svg)

The command in the recording requires the private development checkout. The example models two IDs in a single run. It makes no guarantees about persistence or concurrent requests.

## Which customer actually got the item?

Switch the two customers. The printed values stay the same. Only the receipt tells us who received the item.

| Requests | Expected output | Receipt for 0 | Receipt for 1 |
| --- | --- | --- | --- |
| 0 → 0 → 1 | `true true false 0` | Yes | No |
| 1 → 1 → 0 | `true true false 0` | No | Yes |

## Run the Python checks

The [three tests](evidence/test_receipts.py) cover either customer booking first, a receipt assigned to the wrong customer, and missing or duplicate receipts. With Git and Python 3 installed, run the following commands.

```sh
git clone https://github.com/anthocab2/auren-showcase.git
cd auren-showcase
python3 -m unittest discover -s evidence -v
```

Expect `Ran 3 tests` and `OK`. The tests use sample data and run independently of the private interpreter.

## Two ways a program can fail

- **Before execution** · A [nesting limit example](examples/boundary.aur) starts with `show 7`. An error on the next line prevents even the first print. [Compare the boundary cases](evidence/boundaries.md).
- **During execution** · A [division by zero](examples/combat.aur) produces a [structured diagnostic](evidence/diagnostic.json). It identifies the operator at line 2, column 15 and the function call at line 4, column 12.

The examples document Auren through AUR-007B. The banner and transcript come from the development documentation.

[Anthony Caban](https://github.com/anthocab2) · [Explore the related workspace concept](https://github.com/anthocab2/anthocab2/blob/main/portfolio/README.md)
