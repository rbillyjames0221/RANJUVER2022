extends Node
## Transport-only connection probe. NO login, auth, frame parsing or packet send
## is implemented until exact original Lib_Network compatibility is proven.

signal state_changed(value: String)
var protocol_verified: bool = false
var status_text: String = "OFFLINE"
var _tcp := StreamPeerTCP.new()


func probe_transport(host: String, port: int) -> Error:
    if host.is_empty() or port < 1 or port > 65535:
        return ERR_INVALID_PARAMETER
    disconnect_transport()
    var err: Error = _tcp.connect_to_host(host, port)
    if err == OK:
        _set_status("CONNECTING (NO AUTH)")
    return err


func _process(_delta: float) -> void:
    if status_text == "OFFLINE":
        return
    _tcp.poll()
    var state: StreamPeerTCP.Status = _tcp.get_status()
    if state == StreamPeerTCP.STATUS_CONNECTED:
        if status_text != "TCP OPEN / WIRE UNVERIFIED":
            _set_status("TCP OPEN / WIRE UNVERIFIED")
    elif state == StreamPeerTCP.STATUS_ERROR or state == StreamPeerTCP.STATUS_NONE:
        disconnect_transport()


func disconnect_transport() -> void:
    _tcp.disconnect_from_host()
    protocol_verified = false
    _set_status("OFFLINE")


func _set_status(value: String) -> void:
    if value != status_text:
        status_text = value
        state_changed.emit(value)
