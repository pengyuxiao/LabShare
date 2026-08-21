package com.labshare.exception;

import com.labshare.common.ErrorCode;
import com.labshare.common.Result;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(BusinessException.class)
    ResponseEntity<Result<Void>> business(BusinessException e) { return ResponseEntity.badRequest().body(Result.fail(e.getErrorCode().code, e.getMessage())); }
    @ExceptionHandler(MethodArgumentNotValidException.class)
    ResponseEntity<Result<Void>> validation(MethodArgumentNotValidException e) { return ResponseEntity.badRequest().body(Result.fail(ErrorCode.BAD_REQUEST.code, e.getBindingResult().getFieldErrors().get(0).getDefaultMessage())); }
    @ExceptionHandler(Exception.class)
    ResponseEntity<Result<Void>> unknown(Exception e) { return ResponseEntity.internalServerError().body(Result.fail(ErrorCode.SYSTEM_ERROR.code, "internal error")); }
}
