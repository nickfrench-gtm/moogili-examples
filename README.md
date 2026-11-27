# Moogili REST and MCP examples

Use one verified Moogili account to try source-linked healthcare and energy intelligence. REST, MCP and the browser Playground share one lifetime Free Trial allowance. See [Pricing](https://moogili.com/pricing/) or the [live operation catalog](https://moogili.com/evaluation/v1/catalog) for the current allowance.

1. [Create a Trial API Key](https://moogili.com/account).
2. Set `MOOGILI_EVALUATION_KEY` through your shell or client’s secret store.
3. In a Python 3.12+ environment, install the dependencies with `python -m pip install -r requirements.txt`.

```sh
python moogili_example.py rest
python moogili_example.py mcp
python moogili_example.py mcp --example healthcare
```

The energy example retrieves the Texas state profile. The healthcare example retrieves a consolidated CMS report for facility 455001. Both return structured data with source release references. Each command makes one successful sample operation when it retrieves a result.

- [REST guide](https://moogili.com/developers/api/)
- [MCP guide and Cursor setup](https://moogili.com/developers/mcp/)
- [Operation catalog and sample coverage](https://moogili.com/evaluation/v1/catalog)
- [Service terms](https://moogili.com/terms/)
