package com.labshare.common;

public enum ErrorCode {
    BAD_REQUEST(40000), UNAUTHORIZED(40100), FORBIDDEN(40300), NOT_FOUND(40400), CONFLICT(40900), SYSTEM_ERROR(50000);
    public final int code;
    ErrorCode(int code) { this.code = code; }
}
