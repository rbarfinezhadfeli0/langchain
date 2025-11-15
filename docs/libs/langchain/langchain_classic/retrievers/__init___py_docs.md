# Documentation: libs/langchain/langchain_classic/retrievers/__init__.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/retrievers/__init__.py`
- **Type**: .py
- **Size**: 6488 bytes (6.34 KB)
- **Lines**: 170
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""**Retriever** class returns Documents given a text **query**.

It is more general than a vector store. A retriever does not need to be able to
store documents, only to return (or retrieve) it. Vector stores can be used as
the backbone of a retriever, but there are other types of retrievers as well.
"""

from typing import TYPE_CHECKING, Any

from langchain_classic._api.module_import import create_importer
from langchain_classic.retrievers.contextual_compression import (
    ContextualCompressionRetriever,
)
from langchain_classic.retrievers.ensemble import EnsembleRetriever
from langchain_classic.retrievers.merger_retriever import MergerRetriever
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from langchain_classic.retrievers.multi_vector import MultiVectorRetriever
from langchain_classic.retrievers.parent_document_retriever import (
    ParentDocumentRetriever,
)
from langchain_classic.retrievers.re_phraser import RePhraseQueryRetriever
from langchain_classic.retrievers.self_query.base import SelfQueryRetriever
from langchain_classic.retrievers.time_weighted_retriever import (
    TimeWeightedVectorStoreRetriever,
)

if TYPE_CHECKING:
    from langchain_community.retrievers import (
        AmazonKendraRetriever,
        AmazonKnowledgeBasesRetriever,
        ArceeRetriever,
        ArxivRetriever,
        AzureAISearchRetriever,
        AzureCognitiveSearchRetriever,
        BM25Retriever,
        ChaindeskRetriever,
        ChatGPTPluginRetriever,
        CohereRagRetriever,
        DocArrayRetriever,
        DriaRetriever,
        ElasticSearchBM25Retriever,
        EmbedchainRetriever,
        GoogleCloudEnterpriseSearchRetriever,
        GoogleDocumentAIWarehouseRetriever,
        GoogleVertexAIMultiTurnSearchRetriever,
        GoogleVertexAISearchRetriever,
        KayAiRetriever,
        KNNRetriever,
        LlamaIndexGraphRetriever,
        LlamaIndexRetriever,
        MetalRetriever,
        MilvusRetriever,
        NeuralDBRetriever,
        OutlineRetriever,
        PineconeHybridSearchRetriever,
        PubMedRetriever,
        RemoteLangChainRetriever,
        SVMRetriever,
        TavilySearchAPIRetriever,
        TFIDFRetriever,
        VespaRetriever,
        WeaviateHybridSearchRetriever,
        WebResearchRetriever,
        WikipediaRetriever,
        ZepRetriever,
        ZillizRetriever,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "AmazonKendraRetriever": "langchain_community.retrievers",
    "AmazonKnowledgeBasesRetriever": "langchain_community.retrievers",
    "ArceeRetriever": "langchain_community.retrievers",
    "ArxivRetriever": "langchain_community.retrievers",
    "AzureAISearchRetriever": "langchain_community.retrievers",
    "AzureCognitiveSearchRetriever": "langchain_community.retrievers",
    "ChatGPTPluginRetriever": "langchain_community.retrievers",
    "ChaindeskRetriever": "langchain_community.retrievers",
    "CohereRagRetriever": "langchain_community.retrievers",
    "ElasticSearchBM25Retriever": "langchain_community.retrievers",
    "EmbedchainRetriever": "langchain_community.retrievers",
    "GoogleDocumentAIWarehouseRetriever": "langchain_community.retrievers",
    "GoogleCloudEnterpriseSearchRetriever": "langchain_community.retrievers",
    "GoogleVertexAIMultiTurnSearchRetriever": "langchain_community.retrievers",
    "GoogleVertexAISearchRetriever": "langchain_community.retrievers",
    "KayAiRetriever": "langchain_community.retrievers",
    "KNNRetriever": "langchain_community.retrievers",
    "LlamaIndexGraphRetriever": "langchain_community.retrievers",
    "LlamaIndexRetriever": "langchain_community.retrievers",
    "MetalRetriever": "langchain_community.retrievers",
    "MilvusRetriever": "langchain_community.retrievers",
    "OutlineRetriever": "langchain_community.retrievers",
    "PineconeHybridSearchRetriever": "langchain_community.retrievers",
    "PubMedRetriever": "langchain_community.retrievers",
    "RemoteLangChainRetriever": "langchain_community.retrievers",
    "SVMRetriever": "langchain_community.retrievers",
    "TavilySearchAPIRetriever": "langchain_community.retrievers",
    "BM25Retriever": "langchain_community.retrievers",
    "DriaRetriever": "langchain_community.retrievers",
    "NeuralDBRetriever": "langchain_community.retrievers",
    "TFIDFRetriever": "langchain_community.retrievers",
    "VespaRetriever": "langchain_community.retrievers",
    "WeaviateHybridSearchRetriever": "langchain_community.retrievers",
    "WebResearchRetriever": "langchain_community.retrievers",
    "WikipediaRetriever": "langchain_community.retrievers",
    "ZepRetriever": "langchain_community.retrievers",
    "ZillizRetriever": "langchain_community.retrievers",
    "DocArrayRetriever": "langchain_community.retrievers",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AmazonKendraRetriever",
    "AmazonKnowledgeBasesRetriever",
    "ArceeRetriever",
    "ArxivRetriever",
    "AzureAISearchRetriever",
    "AzureCognitiveSearchRetriever",
    "BM25Retriever",
    "ChaindeskRetriever",
    "ChatGPTPluginRetriever",
    "CohereRagRetriever",
    "ContextualCompressionRetriever",
    "DocArrayRetriever",
    "DriaRetriever",
    "ElasticSearchBM25Retriever",
    "EmbedchainRetriever",
    "EnsembleRetriever",
    "GoogleCloudEnterpriseSearchRetriever",
    "GoogleDocumentAIWarehouseRetriever",
    "GoogleVertexAIMultiTurnSearchRetriever",
    "GoogleVertexAISearchRetriever",
    "KNNRetriever",
    "KayAiRetriever",
    "LlamaIndexGraphRetriever",
    "LlamaIndexRetriever",
    "MergerRetriever",
    "MetalRetriever",
    "MilvusRetriever",
    "MultiQueryRetriever",
    "MultiVectorRetriever",
    "NeuralDBRetriever",
    "OutlineRetriever",
    "ParentDocumentRetriever",
    "PineconeHybridSearchRetriever",
    "PubMedRetriever",
    "RePhraseQueryRetriever",
    "RemoteLangChainRetriever",
    "SVMRetriever",
    "SelfQueryRetriever",
    "TFIDFRetriever",
    "TavilySearchAPIRetriever",
    "TimeWeightedVectorStoreRetriever",
    "VespaRetriever",
    "WeaviateHybridSearchRetriever",
    "WebResearchRetriever",
    "WikipediaRetriever",
    "ZepRetriever",
    "ZillizRetriever",
]

```

---

## High-Level Overview

**Module Description:**
**Retriever** class returns Documents given a text **query**.

It is more general than a vector store. A retriever does not need to be able to
store documents, only to return (or retrieve) it. Vector stores can be used as
the backbone of a retriever, but there are other types of retrievers as well.


**Summary:**
- **Imports**: 50 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 1 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(name)` (line 116)

Look up attributes dynamically.

### Dependencies

**Imported modules:**
- `langchain_classic._api.module_import.create_importer`
- `langchain_classic.retrievers.contextual_compression.ContextualCompressionRetriever`
- `langchain_classic.retrievers.ensemble.EnsembleRetriever`
- `langchain_classic.retrievers.merger_retriever.MergerRetriever`
- `langchain_classic.retrievers.multi_query.MultiQueryRetriever`
- `langchain_classic.retrievers.multi_vector.MultiVectorRetriever`
- `langchain_classic.retrievers.parent_document_retriever.ParentDocumentRetriever`
- `langchain_classic.retrievers.re_phraser.RePhraseQueryRetriever`
- `langchain_classic.retrievers.self_query.base.SelfQueryRetriever`
- `langchain_classic.retrievers.time_weighted_retriever.TimeWeightedVectorStoreRetriever`
- `langchain_community.retrievers.AmazonKendraRetriever`
- `langchain_community.retrievers.AmazonKnowledgeBasesRetriever`
- `langchain_community.retrievers.ArceeRetriever`
- `langchain_community.retrievers.ArxivRetriever`
- `langchain_community.retrievers.AzureAISearchRetriever`
- `langchain_community.retrievers.AzureCognitiveSearchRetriever`
- `langchain_community.retrievers.BM25Retriever`
- `langchain_community.retrievers.ChaindeskRetriever`
- `langchain_community.retrievers.ChatGPTPluginRetriever`
- `langchain_community.retrievers.CohereRagRetriever`
- `langchain_community.retrievers.DocArrayRetriever`
- `langchain_community.retrievers.DriaRetriever`
- `langchain_community.retrievers.ElasticSearchBM25Retriever`
- `langchain_community.retrievers.EmbedchainRetriever`
- `langchain_community.retrievers.GoogleCloudEnterpriseSearchRetriever`
- `langchain_community.retrievers.GoogleDocumentAIWarehouseRetriever`
- `langchain_community.retrievers.GoogleVertexAIMultiTurnSearchRetriever`
- `langchain_community.retrievers.GoogleVertexAISearchRetriever`
- `langchain_community.retrievers.KNNRetriever`
- `langchain_community.retrievers.KayAiRetriever`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/retrievers/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
