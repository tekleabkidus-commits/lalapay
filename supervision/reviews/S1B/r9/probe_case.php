<?php
declare(strict_types=1);
require __DIR__.'/application/vendor/autoload.php';
$policy=require __DIR__.'/application/tools/architecture/policy.php';$results=[];$misses=0;
foreach (['App\\Kernel\\Secrets\\SecretStore','App\\Kernel\\Secrets\\InMemoryLocalSecretStore','App\\Kernel\\Secrets\\UnavailableSecretStore'] as $canonical) {
    if (!interface_exists($canonical)) { class_exists($canonical); }
    foreach (['canonical'=>$canonical,'lowercase'=>strtolower($canonical)] as $variant=>$type) {
        $source='<?php declare(strict_types=1); namespace App\\Modules\\SystemHealth\\Application; use '.$type.' as Adapter; function probe(Adapter $store, $ref): void { $store->read($ref); }';
        $diagnostics=(new LalaPay\Architecture\ArchitectureScanner($policy))->inspectSource('app/Modules/SystemHealth/Application/Probe.php',$source);
        $found=in_array('secret-access-path',array_column($diagnostics,'rule'),true);if (!$found) {$misses++;}
        $results[]=['canonical'=>$canonical,'variant'=>$variant,'source'=>$source,'source_sha256'=>hash('sha256',$source),'php_reflection_canonical_name'=>(new ReflectionClass($type))->getName(),'diagnostics'=>$diagnostics,'required_rule_detected'=>$found];
    }
}
echo json_encode(['scope'=>'AST fixture inspection and PHP type reflection only; no store read executed','cases'=>count($results),'misses'=>$misses,'results'=>$results],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES)."\n";
exit($misses===0?0:1);
