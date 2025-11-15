# Keywords: libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py`.

---

### Classs

#### `HuggingFacePipeline`

- **Type**: class
- **Description**: HuggingFace Pipeline API.

To use, you should have the `transformers` python package installed.

Only supports `text-generation`, `text2text-generation`, `image-text-to-text`,
`summarization` and `tra
- **Line**: 37
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:37](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Methods**: `pre_init_validator`, `from_model_id`, `_identifying_params`, `_llm_type`, `_generate`, `_stream`

#### `StopOnTokens`

- **Type**: class
- **Description**: Class definition: StopOnTokens
- **Line**: 391
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:391](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Methods**: `__call__`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Function: __call__
- **Line**: 392
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:392](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Arguments**: `self`, `input_ids`, `scores`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 316
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:316](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `run_manager`

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 304
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:304](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 313
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:313](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 368
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:368](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `from_model_id`

- **Type**: function
- **Description**: Construct the pipeline object from model_id and task.
- **Line**: 106
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py:106](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline_docs.md)
- **Arguments**: `cls`, `model_id`, `task`, `backend`, `device`, `device_map`, `model_kwargs`, `pipeline_kwargs`, `batch_size`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `importlib.util`

- **Type**: import
- **Description**: Imported module or function: importlib.util

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.language_models.llms.BaseLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.BaseLLM

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.outputs.GenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.GenerationChunk

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_huggingface.utils.import_utils.IMPORT_ERROR`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.IMPORT_ERROR

#### `langchain_huggingface.utils.import_utils.is_ipex_available`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.is_ipex_available

#### `langchain_huggingface.utils.import_utils.is_openvino_available`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.is_openvino_available

#### `langchain_huggingface.utils.import_utils.is_optimum_intel_available`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.is_optimum_intel_available

#### `langchain_huggingface.utils.import_utils.is_optimum_intel_version`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.is_optimum_intel_version

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `Accelerate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `AutoModelForCausalLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `AutoModelForSeq2SeqLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `AutoTokenizer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Backend`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Batch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `CUDA`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Device`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `FloatTensor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `GPUs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `HuggingFace`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `IPEXModelForCausalLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `IPEXModelForSeq2SeqLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `LongTensor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `OVModelForCausalLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `OVModelForSeq2SeqLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `OpenVINO`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Pipeline`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Provide`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Setting`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `StoppingCriteria`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `StoppingCriteriaList`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `TextIteratorStreamer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `Thread`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_pipeline.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
