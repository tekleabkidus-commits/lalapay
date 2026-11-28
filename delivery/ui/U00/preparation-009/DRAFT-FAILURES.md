# Draft preparation failures

The first prepare-primitives.py invocation stopped before writing any draft because its exact-match guard expected a shorter Metric validity expression. The actual source also checks amount !== null. The corrected matcher preserves that full expression and adds only the text hook. No frontend file or frozen packet changed, and no runtime test was executed by that failed invocation.
