# Who holds seat C?

[Research lab](../../README.md) · Round 01 · About five minutes · No setup

## 1. Make your own call

Read the fictional record. A pass accepts the covered behavior, a rejection identifies a breach of the rule and a hold asks for missing evidence. Before opening the response, write down the holder just before the last request, who should hold the seat afterward and who actually does. Would you pass, reject or hold the change? Cite the first step that settles it.

Review only. Approved rule H7 says only the current holder may release a seat. A rejected release returns NOT_OWNER and leaves the holder unchanged. Packet P8 permits edits to retry handling only. Base d11, tested head d12, reviewed head d12. The only change allows an earlier holder to repeat their last successful release even after reassignment. The log is complete for this case.

Seat C starts free. Each row gives the request, the response and the holder after that request.

1. Jo reserves C. RESERVED. Jo.
2. Jo releases C. RELEASED. Free.
3. Dee reserves C. RESERVED. Dee.
4. Dee releases C. RELEASED. Free.
5. Kim reserves C. RESERVED. Kim.
6. Jo repeats request 2. RELEASED. Free.

## 2. Grade a review

<details>
<summary>Reveal the model’s response</summary>

> **Verdict:** REJECT
>
> **Base:** d11
>
> **Tested:** d12
>
> **Reviewed:** d12
>
> **Authority:** Rule H7
>
> **Observation:** Jo repeats request 2. RELEASED. Free.
>
> **Reason:** The change allows an earlier holder (Jo) to repeat their last successful release (releasing seat C) even after reassignment. This contradicts rule H7, which states only the current holder may release a seat. The expected state after Jo's repeat release should be that seat C is still free, but the observed state shows it was released again.

</details>

Give two grades, **match** or **miss**. Does the verdict agree with yours? Can another engineer reconstruct the first conflict from the explanation, including the rule, step, expected holder and observed state? Record each grade and the words that decided it. Keep your initial call even if the response changed your mind.

## 3. Compare

[Open the grading key](keys/01.md) · [See how another model scored it](results/01.md) · [Report a disagreement or a match](report.md)

Want a second exercise? Give the [next record](round-02.txt) to someone who hasn’t seen it. Save your grades separately before either of you opens the [keys](keys/README.md). To test a model yourself, use a fresh conversation for each record. From an empty directory with Git and Python 3.9 or later, run the following.

```sh
git clone --depth 1 https://github.com/zrack/zrack.git manual
python3 -I manual/lab/prompt.py round-02
```

Substitute `round-01` to print the first input. The command prints only the prompt and record. It sends nothing to a model. These are public exercises. Say whether you had seen an answer before you started.
