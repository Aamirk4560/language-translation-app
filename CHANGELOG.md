# Changelog

## First GitHub version

Changes from the original [Hugging Face Space](https://huggingface.co/spaces/aamirk4560/Language_Translation_App):

- Fixed the language pairs that had no matching model, such as English to Portuguese and English to Japanese.
- Pairs without English now work by translating through English.
- Longer texts are translated sentence by sentence and are no longer cut off.
- Limited the `torch` version so that all the models load.
- Added tests.
