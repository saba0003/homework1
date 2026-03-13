| Call | Model                         | Input Tokens | Output Tokens | Total Tokens | Latency (ms) | Cost (paid equiv.) |
|------|-------------------------------|--------------|---------------|--------------|--------------|--------------------|
| 1    | gemini-3-flash-preview        | 19           | 15            | 34           | 2,539        | $0.0000079         |
| 2    | gemini-3.1-flash-lite-preview | 19           | 15            | 34           | 963          | $0.0000079         |

I was genuinely surprised that the Gemini 3.1-flash-lite-preview model was nearly three times faster than the standard
Gemini 3-flash model for the exact same prompt. It was interesting to see that both models returned the identical number
of input and output tokens, suggesting highly consistent tokenization and reasoning for this specific logic puzzle.
