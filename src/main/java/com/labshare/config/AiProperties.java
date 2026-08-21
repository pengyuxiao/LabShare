package com.labshare.config;import org.springframework.boot.context.properties.ConfigurationProperties;
@ConfigurationProperties("labshare.ai") public record AiProperties(String mode,String storagePath){public AiProperties{if(mode==null)mode="mock";if(storagePath==null)storagePath="data/knowledge";}}
