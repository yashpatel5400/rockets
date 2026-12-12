
### 2026-12-12 22:51 UTC test stand uzay_immortal_v2.py|kessler_debris|42
- HTTP 400
- {"error":"bad_request","fee_charged_usd":0.0,"message":"site autonomy compile error: line 2: unterminated string literal"}

### 2026-12-12 22:51 UTC test stand uzay_immortal_v2_c.py|kessler_debris|42
- HTTP 400
- {"error":"bad_request","fee_charged_usd":0.0,"message":"site autonomy compile error: line 31: expected RParen, got Comma"}

### 2026-12-12 22:52 UTC test stand uzay_immortal_v2_c.py|kessler_debris|42
- HTTP 200
- health start 1.0 min 0.02 end 0.02; {"brownout_ticks": 48, "execution_backend": "worker", "fee_charged_usd": 750.0, "final_battery_kwh": 0.0, "final_bus_temp_k": 301.4635883895479, "final_health": 0.019999999999999907, "final_mem": {}, "max_bus_temp_k": 327.8861782840938, "min_bus_temp_k": 280.5249381927324, "ok": false, "overheat_ticks": 0, "remaining_cash_est_usd": 998240.3202102592, "scenario": "kessler_debris", "survived": false, "ticks_simulated": 72, "total_boiloff_t": 1.6327409995537523, "total_mined_t": 0.0, "vm_fault": "line 3: unknown function 'g'"}

### 2026-12-12 22:52 UTC test stand uzay_immortal_v3.py|kessler_debris|42
- HTTP 200
- health start 1.0 min 1.0 end 1.0; {"brownout_ticks": 0, "execution_backend": "worker", "fee_charged_usd": 750.0, "final_battery_kwh": 480.0, "final_bus_temp_k": 271.84936502769847, "final_health": 1.0, "final_mem": {"last_h": 1.0, "n": 72.0, "parts": 4.0}, "max_bus_temp_k": 288.0, "min_bus_temp_k": 271.84911096991044, "ok": true, "overheat_ticks": 0, "remaining_cash_est_usd": 997490.3202102592, "scenario": "kessler_debris", "survived": true, "ticks_simulated": 72, "total_boiloff_t": 1.5157164874750215, "total_mined_t": 0.0, "vm_fault": null}

### 2026-12-12 22:52 UTC test stand uzay_immortal_v3.py|orbital_conjunction|42
- HTTP 200
- health start 1.0 min 1.0 end 1.0; {"brownout_ticks": 0, "execution_backend": "worker", "fee_charged_usd": 750.0, "final_battery_kwh": 480.0, "final_bus_temp_k": 271.84936502769847, "final_health": 1.0, "final_mem": {"last_h": 1.0, "n": 72.0, "parts": 4.0}, "max_bus_temp_k": 288.0, "min_bus_temp_k": 271.84911096991044, "ok": true, "overheat_ticks": 0, "remaining_cash_est_usd": 996740.3202102592, "scenario": "orbital_conjunction", "survived": true, "ticks_simulated": 72, "total_boiloff_t": 1.5157164874750215, "total_mined_t": 0.0, "vm_fault": null}
