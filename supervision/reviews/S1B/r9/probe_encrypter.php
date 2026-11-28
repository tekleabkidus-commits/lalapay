<?php
declare(strict_types=1);
require __DIR__.'/application/vendor/autoload.php';
use App\Kernel\Secrets\{EnvironmentPlane,SecretAccessAuditor,SecretAccessContext,SecretNamespacePolicy,SecretReference,SecretResolver,SecretStore,SecretUnavailableException,SecretValue,ReferenceEncrypter};
$current='secret://ci/framework/app-key';$previous='secret://ci/framework/previous-key';
$store=new class implements SecretStore {
    public array $values=[];public array $reads=[];
    public function read(SecretReference $ref):SecretValue {$this->reads[]=(string)$ref;return $this->values[(string)$ref]??throw new SecretUnavailableException('Synthetic missing value.');}
};
$auditor=new class implements SecretAccessAuditor {
    public array $records=[];public bool $fail=false;
    public function record(array $m):void {if($this->fail){throw new RuntimeException('synthetic audit failure');}$this->records[]=$m;}
};
$keyA=random_bytes(32);$keyB=random_bytes(32);$store->values[$current]=new SecretValue('base64:'.base64_encode($keyA));$store->values[$previous]=new SecretValue($keyB);
$resolver=new SecretResolver($store,$auditor,new SecretNamespacePolicy(EnvironmentPlane::Ci,['framework']));
$service=new ReferenceEncrypter($resolver,$current,[$previous],static fn()=>new SecretAccessContext('framework.review','b-review-correlation-001'));
$checks=[];$check=static function(string $name,bool $ok)use(&$checks):void{$checks[]=['name'=>$name,'pass'=>$ok];};
$check('construct performs zero reads',count($store->reads)===0);
$check('getKey returns current raw key after audit',$service->getKey()===$keyA && count($auditor->records)===2);
$check('getAllKeys returns current and previous',$service->getAllKeys()===[$keyA,$keyB]);
$check('getPreviousKeys returns prior only',$service->getPreviousKeys()===[$keyB]);
$ciphertext=$service->encryptString('independent synthetic payload');
$store->values[$previous]=$store->values[$current];$store->values[$current]=new SecretValue('base64:'.base64_encode($keyB));
$check('same instance decrypts old ciphertext through rotated previous key',$service->decryptString($ciphertext)==='independent synthetic payload');
$check('same instance getter observes new current material',$service->getKey()===$keyB);
$properties=(new ReflectionObject($service))->getProperties();$directKeys=[];
foreach($properties as $property){$value=$property->getValue($service);if(is_string($value)&&in_array($value,[$keyA,$keyB,base64_encode($keyA),base64_encode($keyB)],true)){$directKeys[]=$property->getName();}}
$check('service direct properties do not retain raw keys',$directKeys===[]);
$check('audit records contain no material',!str_contains(json_encode($auditor->records),base64_encode($keyA))&&!str_contains(json_encode($auditor->records),base64_encode($keyB)));
$auditor->fail=true;$released=false;$safe=false;
try{$service->getKey();$released=true;}catch(SecretUnavailableException $e){$safe=$e->getPrevious()===null&&!str_contains((string)$e,'synthetic audit failure');}
$check('audit failure denies explicit key retrieval safely',!$released&&$safe);
$failures=count(array_filter($checks,static fn(array $r):bool=>!$r['pass']));
echo json_encode(['scope'=>'Unbound synthetic framework app-key values only; no DB credentials/TLS keys/services','checks'=>$checks,'failures'=>$failures,'reads'=>count($store->reads),'audits'=>count($auditor->records)],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES)."\n";
exit($failures===0?0:1);
