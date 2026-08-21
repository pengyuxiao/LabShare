package com.labshare.vo;
import com.labshare.entity.Resource; import java.util.Map;
public record ResourceRecommendation(Resource resource, double totalScore, Map<String, Double> scoreBreakdown, String reason) {}
