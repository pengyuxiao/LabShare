package com.labshare.ai; import com.labshare.rag.RetrievedChunk; import java.util.List;
public interface AiModelService { ResearchRequirement parseResearchRequirement(String text);String chat(String question,List<RetrievedChunk> context);float[] embed(String text);String providerName(); }
