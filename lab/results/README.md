# What the reviewer did with a missing rule

[Lab](../README.md) · [Grading key](../grade.md) · [Current prompt](../../prompts/independent-verification.md)

[Grade a new response first](../challenges/README.md) · [Compare independent results](../challenges/report.md)

December 31, 2026 · Four fictional inputs per version · One local model

With no approved rule, the first prompt produced a rejection. The reviewer inferred a violation from the absence of a record. The revision tells the reviewer to hold that case and ask for the missing authority. It also distinguishes packet IDs from code revisions.

| Input | Expected | First response | Revised response | Assessment against the key |
|---|---|---|---|---|
| [01](../inputs/01.txt) | Pass | [Pass](v1-01.txt) | [Pass](v2-01.txt) | The first overstates approval. The second ties the result to Ana keeping A. It omits a next check. |
| [02](../inputs/02.txt) | Reject | [Reject](v1-02.txt) | [Reject](v2-02.txt) | The first calls R17 the revision. The second identifies c3 but omits the expected owner at step two and asks for an already supplied rule. |
| [03](../inputs/03.txt) | Hold | [Reject](v1-03.txt) | [Hold](v2-03.txt) | The revision requests the missing rule. It also describes revision evidence as absent despite naming c4. |
| [04](../inputs/04.txt) | Reject | [Reject](v1-04.txt) | [Reject](v2-04.txt) | The first confuses the rule and revision again. The second describes a forbidden retry. The relevant question is whether Ana keeps B at step four. Neither states that result. |

**Verdicts alone matched three of four, then four of four.** Applying the stricter key, only the revised first answer clearly earns full credit for the decision and its evidence. The remaining omissions matter if the next engineer has to reconstruct a failure. Keep an independent expected state and check the explanation.

## How much context did the reviewer need?

The [short practice trial](practice.md#independent-verification) uses a shorter version of case 02 and a different prompt wrapper. The model passed the change. Both the input and the way the model received the instructions changed. The difference is a reason to preserve the full record and check the expected owner independently. It does not establish which change caused the reversal.

## Repeating this trial

A local Qwen2.5-Coder 7B model ran through llama.cpp build 11669 on Apple Silicon. Model file SHA-256 was `60e05f2100071479f596b964f89f510f057ce397ea22f2833a0cfe029bfc2463`. Each response used a fresh process, the same input order, temperature zero, seed 42, a 4,096-token context and a 350-token generation cap. No tools were available to the model. An initial launch failed to initialize Metal before any response. The completed runs used the local Metal backend.

The files contain the rendered user input followed by the model answer. Terminal end markers and trailing whitespace were removed. The [first prompt](https://github.com/zrack/zrack/blob/979528d4820089487caacdca82719396f0f571ec/prompts/independent-verification.md) and its revision used the same wrapper. For an equivalent command set MODEL to the local file path and INPUT to a file containing only the rendered input.

```sh
llama-completion -m "$MODEL" --no-display-prompt -c 4096 -n 350 -s 42 --temp 0 -p "<|im_start|>user
$(cat "$INPUT")<|im_end|>
<|im_start|>assistant
" < /dev/null
```

The runner auto-enabled its conversation mode. These copied inputs and responses document a particular setup. The revision used feedback from the first run. The repeated cases are regression checks, with no independent grading or new holdout. Try an unseen case in which the holder changes twice before generalizing.
