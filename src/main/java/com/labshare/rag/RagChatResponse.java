package com.labshare.rag;import java.util.List;public record RagChatResponse(String answer,List<RagSource> sources,int retrievedChunks,String provider,boolean advisoryOnly){}
