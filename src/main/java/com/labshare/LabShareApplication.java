package com.labshare;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import com.labshare.config.*;

@EnableScheduling
@EnableConfigurationProperties({LabShareProperties.class,AiProperties.class,RagProperties.class})
@MapperScan("com.labshare.mapper")
@SpringBootApplication
public class LabShareApplication {
    public static void main(String[] args) { SpringApplication.run(LabShareApplication.class, args); }
}
