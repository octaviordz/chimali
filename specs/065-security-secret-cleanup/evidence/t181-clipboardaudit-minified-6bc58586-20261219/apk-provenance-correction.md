# API 35 minified clipboard APK provenance correction

The pre-run record for run `minified-bc49d629-77be-46fd-bd98-4e272145a877` lists local target SHA-256 beginning `f6e72d6a` and installed target SHA-256 beginning `6e4a3e9b`. This contradicts the exact-APK attribution in the historical failure analysis. Treat the FileNotFoundException result as an observed test failure with mismatched target provenance.

The pre-run record for `minified-8048f188-f0dd-4abd-adce-9e495da46db6` lists matching local and installed target and instrumentation hashes. This retry failed with IllegalStateException. The underlying cause remains unverified.

The original failure analysis, pre-run records and instrumentation transcripts are preserved.
