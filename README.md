# nanoGPT | Build along

Hum ek chhota character-level language model banayenge. Har lesson ko alag run kar sakte ho.

[Lesson 01 ka code](lessons/01_tokenizer.py) · Python 3 · Koi extra package nahi chahiye.

## 01 · Character tokenizer

Project folder mein terminal kholo aur run karo.

```powershell
python lessons/01_tokenizer.py
```

Expected output

```text
Vocabulary: {'a': 0, 'b': 1, 'n': 2}
Token IDs: [1, 0, 2, 0, 2, 0]
Decoded: banana
```

`banana` mein 6 positions hain aur 3 unique characters hain. Sorted list
`['a', 'b', 'n']` unhe IDs deti hai. Har baar jab `a` aata hai, uski ID 0 hoti hai.
`encode` har character ki ID lookup karta hai. `decode` har ID se character
nikal kar sabko jodta hai. IDs sirf labels hain. Model abhi train nahi hua hai.

| Character | b | a | n | a | n | a |
| --- | --- | --- | --- | --- | --- | --- |
| ID | 1 | 0 | 2 | 0 | 2 | 0 |

**Tumhari baari** — isi vocabulary se `naan` ki IDs pehle paper par likho.
Phir file ke end mein `print(encode("naan"))` add karke run karo aur compare karo.
Agar `encode("mango")` try karo toh pehle kis character par lookup fail hoga? Kyun?

Agla lesson inhi IDs se next-character prediction ke liye input aur target banana hai.

## GitHub se naye lessons lena

Pehli baar ek khaali project folder mein terminal khol kar `git clone https://github.com/aryamaddy/nanoGPT.git .` chalao.
Uske baad har naye lesson ke liye project folder mein `git pull --ff-only` chalao.
Agar Git local changes ki warning de, apna attempt alag save kar lena.
